#!/usr/bin/env python3
"""Local ASR helpers for bilibili-summarizer.

Priority is configurable via ``engine``:
- auto: model-aware order (large-v3 family prefers whisper-cpp first)
- faster-whisper: only faster-whisper
- whisper-cpp: only whisper-cpp
"""

from __future__ import annotations

import hashlib
import os
import shutil
import subprocess
import tempfile
import time
import urllib.error
import urllib.request
from pathlib import Path
from typing import Dict, List, Optional

SUPPORTED_MODELS = {"tiny", "base", "small", "large-v3", "large-v3-turbo"}
FASTER_WHISPER_MODELS = {"tiny", "base", "small", "large-v3"}
LARGE_MODELS = {"large-v3", "large-v3-turbo"}

ERROR_WHISPERCPP_MODEL_MISSING = "E_WHISPERCPP_MODEL_MISSING"
ERROR_MODEL_DOWNLOAD_FAILED = "E_MODEL_DOWNLOAD_FAILED"
ERROR_MODEL_CHECKSUM_MISMATCH = "E_MODEL_CHECKSUM_MISMATCH"

MODEL_SHA1 = {
    "large-v3": "ad82bf6a9043ceed055076d0fd39f5f186ff8062",
    "large-v3-turbo": "4af2b29d7ec73d781377bfd1758ca957a807e941",
}

MODEL_MISSING_POLICIES = {"auto-download", "error", "fallback-base", "fallback-danmaku"}


def _normalize_model_name(model: str) -> str:
    model_name = (model or "").strip()
    if model_name in SUPPORTED_MODELS:
        return model_name
    return "base"


def _result(
    ok: bool,
    backend: str,
    text: str = "",
    errors: Optional[List[str]] = None,
    resolved_model: Optional[str] = None,
    decode_params: Optional[Dict[str, object]] = None,
    whispercpp_model_path: Optional[str] = None,
    fatal_error: Optional[str] = None,
    model_auto_downloaded: bool = False,
    model_download_url: Optional[str] = None,
    model_download_bytes: Optional[int] = None,
    model_download_seconds: Optional[float] = None,
    fallback_model: Optional[str] = None,
) -> Dict[str, object]:
    payload: Dict[str, object] = {
        "ok": ok,
        "backend": backend,
        "text": text,
        "errors": errors or [],
        "model_auto_downloaded": model_auto_downloaded,
        "model_download_url": model_download_url,
        "model_download_bytes": model_download_bytes,
        "model_download_seconds": model_download_seconds,
    }
    if resolved_model:
        payload["resolved_model"] = resolved_model
    if decode_params is not None:
        payload["decode_params"] = decode_params
    if whispercpp_model_path:
        payload["whispercpp_model_path"] = whispercpp_model_path
    if fatal_error:
        payload["fatal_error"] = fatal_error
    if fallback_model:
        payload["fallback_model"] = fallback_model
    return payload


def _append_unique(errors: List[str], new_items: List[str]) -> None:
    seen = set(errors)
    for item in new_items:
        if item not in seen:
            errors.append(item)
            seen.add(item)


def _build_decode_params(
    beam_size: int,
    best_of: int,
    no_gpu: bool,
    vad: bool,
    no_speech_thold: float,
    suppress_nst: bool,
    no_fallback: bool,
) -> Dict[str, object]:
    bounded_no_speech_thold = max(0.0, min(1.0, float(no_speech_thold)))
    return {
        "beam_size": max(1, int(beam_size)),
        "best_of": max(1, int(best_of)),
        "no_gpu": bool(no_gpu),
        "vad": bool(vad),
        "no_speech_thold": bounded_no_speech_thold,
        "suppress_nst": bool(suppress_nst),
        "no_fallback": bool(no_fallback),
    }


def _sha1_file(path: Path) -> str:
    h = hashlib.sha1()
    with path.open("rb") as f:
        while True:
            chunk = f.read(1024 * 1024)
            if not chunk:
                break
            h.update(chunk)
    return h.hexdigest()


def _download_file(
    url: str,
    target_path: Path,
    timeout: int,
    retries: int,
    debug: bool,
) -> Dict[str, object]:
    attempts = max(1, int(retries) + 1)
    last_error = "unknown error"
    start = time.time()

    target_path.parent.mkdir(parents=True, exist_ok=True)
    tmp_path = target_path.with_suffix(target_path.suffix + ".part")

    for attempt in range(1, attempts + 1):
        try:
            if tmp_path.exists():
                tmp_path.unlink()

            req = urllib.request.Request(
                url,
                headers={"User-Agent": "Mozilla/5.0 (bilibili-summarizer/1.0)"},
            )
            with urllib.request.urlopen(req, timeout=timeout) as resp, tmp_path.open("wb") as out:
                while True:
                    chunk = resp.read(1024 * 1024)
                    if not chunk:
                        break
                    out.write(chunk)

            if not tmp_path.exists() or tmp_path.stat().st_size <= 0:
                raise RuntimeError("downloaded file is empty")

            tmp_path.replace(target_path)
            elapsed = time.time() - start
            return {
                "ok": True,
                "bytes": target_path.stat().st_size,
                "seconds": elapsed,
            }
        except Exception as exc:  # pragma: no cover - network dependent
            last_error = str(exc)
            if debug:
                print(f"[debug] model download failed (attempt {attempt}/{attempts}): {last_error}")
            if tmp_path.exists():
                try:
                    tmp_path.unlink()
                except OSError:
                    pass

    elapsed = time.time() - start
    return {"ok": False, "error": last_error, "seconds": elapsed}


def _resolve_model_missing_policy(policy: str) -> str:
    value = (policy or "").strip()
    if value in MODEL_MISSING_POLICIES:
        return value
    return "auto-download"


def _find_whisper_cpp_bin() -> Optional[str]:
    env_bin = os.getenv("WHISPER_CPP_BIN")
    if env_bin:
        path = Path(env_bin).expanduser()
        if path.exists() and path.is_file():
            return str(path)

    candidates = ["whisper-cli", "whisper-cpp", "main"]
    for name in candidates:
        found = shutil.which(name)
        if found:
            return found
    return None


def _find_whisper_cpp_model(
    model: str,
    explicit_model_path: Optional[str] = None,
    model_cache_dir: Optional[str] = None,
) -> Optional[Path]:
    model_name = _normalize_model_name(model)
    filename = f"ggml-{model_name}.bin"

    if explicit_model_path:
        direct = Path(explicit_model_path).expanduser()
        if direct.exists() and direct.is_file():
            return direct

    env_path = os.getenv("WHISPER_CPP_MODEL")
    if env_path:
        path = Path(env_path).expanduser()
        if path.exists() and path.is_file():
            return path

    candidates: List[Path] = []
    if model_cache_dir:
        candidates.append(Path(model_cache_dir).expanduser() / filename)
    candidates.extend(
        [
            Path.home() / ".cache" / "whisper" / "models" / filename,
            Path.home() / ".local" / "share" / "whisper" / filename,
            Path("/opt/homebrew/share/whisper") / filename,
            Path("/usr/local/share/whisper") / filename,
            Path.cwd() / filename,
        ]
    )

    for path in candidates:
        if path.exists() and path.is_file():
            return path

    return None


def _ensure_whispercpp_large_model(
    model_name: str,
    model_missing_policy: str,
    model_cache_dir: str,
    model_download_base_url: str,
    model_download_timeout: int,
    model_download_retries: int,
    debug: bool,
) -> Dict[str, object]:
    decode_meta = {
        "model_auto_downloaded": False,
        "model_download_url": None,
        "model_download_bytes": None,
        "model_download_seconds": None,
    }

    policy = _resolve_model_missing_policy(model_missing_policy)
    filename = f"ggml-{model_name}.bin"

    if policy == "fallback-base":
        return {
            "ok": False,
            "errors": [
                ERROR_WHISPERCPP_MODEL_MISSING,
                f"whisper-cpp model missing for {model_name}, fallback to base requested",
            ],
            "fatal_error": None,
            "fallback_model": "base",
            **decode_meta,
        }

    if policy == "fallback-danmaku":
        return {
            "ok": False,
            "errors": [
                ERROR_WHISPERCPP_MODEL_MISSING,
                f"whisper-cpp model missing for {model_name}",
            ],
            "fatal_error": None,
            **decode_meta,
        }

    if policy == "error":
        return {
            "ok": False,
            "errors": [
                ERROR_WHISPERCPP_MODEL_MISSING,
                f"whisper-cpp model missing for {model_name}",
            ],
            "fatal_error": ERROR_WHISPERCPP_MODEL_MISSING,
            **decode_meta,
        }

    # auto-download
    base_url = model_download_base_url.rstrip("/")
    download_url = f"{base_url}/{filename}"
    target_path = Path(model_cache_dir).expanduser() / filename
    result = _download_file(
        download_url,
        target_path,
        timeout=max(60, int(model_download_timeout)),
        retries=max(0, int(model_download_retries)),
        debug=debug,
    )
    if not result.get("ok"):
        return {
            "ok": False,
            "errors": [
                ERROR_MODEL_DOWNLOAD_FAILED,
                f"failed to download model {filename}: {result.get('error', 'unknown')}",
            ],
            "fatal_error": ERROR_MODEL_DOWNLOAD_FAILED,
            "model_auto_downloaded": False,
            "model_download_url": download_url,
            "model_download_bytes": None,
            "model_download_seconds": result.get("seconds"),
        }

    actual_sha1 = _sha1_file(target_path)
    expected_sha1 = MODEL_SHA1.get(model_name)
    if expected_sha1 and actual_sha1 != expected_sha1:
        try:
            target_path.unlink()
        except OSError:
            pass
        return {
            "ok": False,
            "errors": [
                ERROR_MODEL_CHECKSUM_MISMATCH,
                f"model checksum mismatch for {filename}: expected {expected_sha1}, got {actual_sha1}",
            ],
            "fatal_error": ERROR_MODEL_CHECKSUM_MISMATCH,
            "model_auto_downloaded": True,
            "model_download_url": download_url,
            "model_download_bytes": result.get("bytes"),
            "model_download_seconds": result.get("seconds"),
        }

    return {
        "ok": True,
        "path": target_path,
        "errors": [],
        "fatal_error": None,
        "model_auto_downloaded": True,
        "model_download_url": download_url,
        "model_download_bytes": result.get("bytes"),
        "model_download_seconds": result.get("seconds"),
    }


def _try_faster_whisper(audio_path: Path, model: str, lang: str, debug: bool) -> Dict[str, object]:
    model_name = _normalize_model_name(model)
    if model_name not in FASTER_WHISPER_MODELS:
        return _result(
            False,
            "faster-whisper",
            errors=[f"faster-whisper model is unsupported: {model_name}"],
            resolved_model=model_name,
        )

    try:
        from faster_whisper import WhisperModel  # type: ignore
    except ImportError:
        return _result(
            False,
            "faster-whisper",
            errors=["faster-whisper is not installed"],
            resolved_model=model_name,
        )

    try:
        whisper = WhisperModel(model_name, device="cpu", compute_type="int8")
        segments, _ = whisper.transcribe(
            str(audio_path),
            language=lang,
            beam_size=1,
            vad_filter=True,
        )

        lines: List[str] = []
        for segment in segments:
            text = (segment.text or "").strip()
            if text:
                lines.append(text)

        final_text = "\n".join(lines).strip()
        if not final_text:
            return _result(
                False,
                "faster-whisper",
                errors=["faster-whisper returned empty transcript"],
                resolved_model=model_name,
                decode_params={"beam_size": 1, "best_of": 1, "no_gpu": True},
            )

        return _result(
            True,
            "faster-whisper",
            text=final_text,
            resolved_model=model_name,
            decode_params={"beam_size": 1, "best_of": 1, "no_gpu": True},
        )
    except Exception as exc:  # pragma: no cover - runtime-dependent
        if debug:
            return _result(
                False,
                "faster-whisper",
                errors=[f"faster-whisper failed: {exc!r}"],
                resolved_model=model_name,
                decode_params={"beam_size": 1, "best_of": 1, "no_gpu": True},
            )
        return _result(
            False,
            "faster-whisper",
            errors=[f"faster-whisper failed: {exc}"],
            resolved_model=model_name,
            decode_params={"beam_size": 1, "best_of": 1, "no_gpu": True},
        )


def _try_whisper_cpp(
    audio_path: Path,
    model: str,
    lang: str,
    debug: bool,
    whispercpp_model_path: Optional[str],
    whispercpp_beam_size: int,
    whispercpp_best_of: int,
    whispercpp_no_gpu: bool,
    whispercpp_vad: bool,
    whispercpp_no_speech_thold: float,
    whispercpp_suppress_nst: bool,
    whispercpp_no_fallback: bool,
    model_missing_policy: str,
    model_download_timeout: int,
    model_download_retries: int,
    model_cache_dir: str,
    model_download_base_url: str,
) -> Dict[str, object]:
    model_name = _normalize_model_name(model)
    decode_params = _build_decode_params(
        whispercpp_beam_size,
        whispercpp_best_of,
        whispercpp_no_gpu,
        whispercpp_vad,
        whispercpp_no_speech_thold,
        whispercpp_suppress_nst,
        whispercpp_no_fallback,
    )

    whisper_bin = _find_whisper_cpp_bin()
    if not whisper_bin:
        return _result(
            False,
            "whisper-cpp",
            errors=["whisper-cpp executable not found"],
            resolved_model=model_name,
            decode_params=decode_params,
        )

    model_path = _find_whisper_cpp_model(
        model_name,
        explicit_model_path=whispercpp_model_path,
        model_cache_dir=model_cache_dir,
    )

    download_meta = {
        "model_auto_downloaded": False,
        "model_download_url": None,
        "model_download_bytes": None,
        "model_download_seconds": None,
    }

    if model_path is None and model_name in LARGE_MODELS:
        ensured = _ensure_whispercpp_large_model(
            model_name=model_name,
            model_missing_policy=model_missing_policy,
            model_cache_dir=model_cache_dir,
            model_download_base_url=model_download_base_url,
            model_download_timeout=model_download_timeout,
            model_download_retries=model_download_retries,
            debug=debug,
        )
        download_meta = {
            "model_auto_downloaded": bool(ensured.get("model_auto_downloaded", False)),
            "model_download_url": ensured.get("model_download_url"),
            "model_download_bytes": ensured.get("model_download_bytes"),
            "model_download_seconds": ensured.get("model_download_seconds"),
        }
        if ensured.get("ok"):
            model_path = ensured.get("path")
        else:
            return _result(
                False,
                "whisper-cpp",
                errors=list(ensured.get("errors", [])),
                resolved_model=model_name,
                decode_params=decode_params,
                fatal_error=ensured.get("fatal_error"),
                fallback_model=ensured.get("fallback_model"),
                **download_meta,
            )

    if model_path is None:
        return _result(
            False,
            "whisper-cpp",
            errors=[
                "whisper-cpp model file not found",
                "Set --whispercpp-model-path or WHISPER_CPP_MODEL",
                "Install ggml model: tiny/base/small/large-v3/large-v3-turbo",
            ],
            resolved_model=model_name,
            decode_params=decode_params,
            **download_meta,
        )

    with tempfile.TemporaryDirectory(prefix="whisper_cpp_") as tmp_dir:
        out_prefix = Path(tmp_dir) / "transcript"

        def _build_cmd(use_no_gpu: bool, use_vad: bool) -> List[str]:
            cmd = [
                whisper_bin,
                "-m",
                str(model_path),
                "-f",
                str(audio_path),
                "-l",
                lang,
                "-bs",
                str(decode_params["beam_size"]),
                "-bo",
                str(decode_params["best_of"]),
                "-nth",
                str(decode_params["no_speech_thold"]),
                "-otxt",
                "-of",
                str(out_prefix),
                "-np",
            ]
            if use_vad:
                cmd.append("--vad")
            if decode_params["suppress_nst"]:
                cmd.append("-sns")
            if decode_params["no_fallback"]:
                cmd.append("-nf")
            if use_no_gpu:
                cmd.append("-ng")
            return cmd

        initial_no_gpu = bool(decode_params["no_gpu"])
        initial_vad = bool(decode_params["vad"])
        raw_attempts: List[tuple[bool, bool, str]] = [
            (initial_no_gpu, initial_vad, "default"),
        ]
        if initial_vad:
            raw_attempts.append((initial_no_gpu, False, "without-vad"))
        if not initial_no_gpu:
            raw_attempts.append((True, initial_vad, "cpu"))
            if initial_vad:
                raw_attempts.append((True, False, "cpu-without-vad"))

        attempts: List[tuple[bool, bool, str]] = []
        seen_attempts = set()
        for use_no_gpu, use_vad, label in raw_attempts:
            key = (use_no_gpu, use_vad)
            if key in seen_attempts:
                continue
            seen_attempts.add(key)
            attempts.append((use_no_gpu, use_vad, label))

        failures: List[str] = []
        succeeded = False
        for use_no_gpu, use_vad, label in attempts:
            proc = subprocess.run(_build_cmd(use_no_gpu=use_no_gpu, use_vad=use_vad), capture_output=True, text=True)
            if proc.returncode == 0:
                if use_no_gpu != bool(decode_params["no_gpu"]) or use_vad != bool(decode_params["vad"]):
                    decode_params = dict(decode_params)
                    decode_params["no_gpu"] = use_no_gpu
                    decode_params["vad"] = use_vad
                succeeded = True
                break

            stderr = (proc.stderr or proc.stdout or "").strip()
            if not stderr:
                stderr = "unknown whisper-cpp error"
            failures.append(f"[{label}] {stderr}")

        if not succeeded:
            return _result(
                False,
                "whisper-cpp",
                errors=[f"whisper-cpp failed: {' | '.join(failures)}"],
                resolved_model=model_name,
                decode_params=decode_params,
                whispercpp_model_path=str(model_path),
                **download_meta,
            )

        txt_path = out_prefix.with_suffix(".txt")
        if not txt_path.exists():
            return _result(
                False,
                "whisper-cpp",
                errors=["whisper-cpp output txt not found"],
                resolved_model=model_name,
                decode_params=decode_params,
                whispercpp_model_path=str(model_path),
                **download_meta,
            )

        text = txt_path.read_text(encoding="utf-8", errors="ignore").strip()
        if not text:
            return _result(
                False,
                "whisper-cpp",
                errors=["whisper-cpp returned empty transcript"],
                resolved_model=model_name,
                decode_params=decode_params,
                whispercpp_model_path=str(model_path),
                **download_meta,
            )

        return _result(
            True,
            "whisper-cpp",
            text=text,
            resolved_model=model_name,
            decode_params=decode_params,
            whispercpp_model_path=str(model_path),
            **download_meta,
        )


def transcribe_audio(
    audio_path: Path,
    model: str = "base",
    lang: str = "zh",
    debug: bool = False,
    engine: str = "auto",
    whispercpp_model_path: Optional[str] = None,
    whispercpp_beam_size: int = 3,
    whispercpp_best_of: int = 1,
    whispercpp_no_gpu: bool = False,
    whispercpp_vad: bool = True,
    whispercpp_no_speech_thold: float = 0.40,
    whispercpp_suppress_nst: bool = True,
    whispercpp_no_fallback: bool = True,
    model_missing_policy: str = "auto-download",
    model_download_timeout: int = 1800,
    model_download_retries: int = 2,
    model_cache_dir: Optional[str] = None,
    model_download_base_url: str = "https://huggingface.co/ggerganov/whisper.cpp/resolve/main",
) -> Dict[str, object]:
    """Transcribe audio locally.

    Returns a dict:
    {
      ok: bool,
      backend: "faster-whisper" | "whisper-cpp" | "none",
      text: str,
      errors: [str, ...],
      resolved_model?: str,
      decode_params?: {beam_size, best_of, no_gpu, vad, no_speech_thold, suppress_nst, no_fallback},
      whispercpp_model_path?: str,
      model_auto_downloaded: bool,
      model_download_url?: str,
      model_download_bytes?: int,
      model_download_seconds?: float,
      fatal_error?: str
    }
    """
    model_name = _normalize_model_name(model)
    if engine not in {"auto", "faster-whisper", "whisper-cpp"}:
        engine = "auto"
    model_missing_policy = _resolve_model_missing_policy(model_missing_policy)

    cache_dir = str((Path(model_cache_dir).expanduser() if model_cache_dir else (Path.home() / ".cache" / "whisper" / "models")))

    decode_params = _build_decode_params(
        whispercpp_beam_size,
        whispercpp_best_of,
        whispercpp_no_gpu,
        whispercpp_vad,
        whispercpp_no_speech_thold,
        whispercpp_suppress_nst,
        whispercpp_no_fallback,
    )

    if not audio_path.exists():
        return _result(
            False,
            "none",
            errors=[f"audio file not found: {audio_path}"],
            resolved_model=model_name,
            decode_params=decode_params,
            whispercpp_model_path=whispercpp_model_path,
        )

    if engine == "faster-whisper":
        attempts: List[str] = ["faster-whisper"]
    elif engine == "whisper-cpp":
        attempts = ["whisper-cpp"]
    else:
        if model_name in LARGE_MODELS:
            attempts = ["whisper-cpp"]
        else:
            attempts = ["faster-whisper", "whisper-cpp"]

    all_errors: List[str] = []
    last_meta: Dict[str, object] = {
        "resolved_model": model_name,
        "decode_params": decode_params,
        "whispercpp_model_path": whispercpp_model_path,
        "model_auto_downloaded": False,
        "model_download_url": None,
        "model_download_bytes": None,
        "model_download_seconds": None,
    }

    idx = 0
    while idx < len(attempts):
        attempt = attempts[idx]
        idx += 1

        if attempt == "faster-whisper":
            result = _try_faster_whisper(audio_path, model=model_name, lang=lang, debug=debug)
        else:
            result = _try_whisper_cpp(
                audio_path=audio_path,
                model=model_name,
                lang=lang,
                debug=debug,
                whispercpp_model_path=whispercpp_model_path,
                whispercpp_beam_size=int(decode_params["beam_size"]),
                whispercpp_best_of=int(decode_params["best_of"]),
                whispercpp_no_gpu=bool(decode_params["no_gpu"]),
                whispercpp_vad=bool(decode_params["vad"]),
                whispercpp_no_speech_thold=float(decode_params["no_speech_thold"]),
                whispercpp_suppress_nst=bool(decode_params["suppress_nst"]),
                whispercpp_no_fallback=bool(decode_params["no_fallback"]),
                model_missing_policy=model_missing_policy,
                model_download_timeout=model_download_timeout,
                model_download_retries=model_download_retries,
                model_cache_dir=cache_dir,
                model_download_base_url=model_download_base_url,
            )

        last_meta["resolved_model"] = result.get("resolved_model") or model_name
        if result.get("decode_params") is not None:
            last_meta["decode_params"] = result.get("decode_params")
        if result.get("whispercpp_model_path") is not None:
            last_meta["whispercpp_model_path"] = result.get("whispercpp_model_path")
        if result.get("model_download_url") is not None:
            last_meta["model_download_url"] = result.get("model_download_url")
        if result.get("model_download_bytes") is not None:
            last_meta["model_download_bytes"] = result.get("model_download_bytes")
        if result.get("model_download_seconds") is not None:
            last_meta["model_download_seconds"] = result.get("model_download_seconds")
        if result.get("model_auto_downloaded") is True:
            last_meta["model_auto_downloaded"] = True

        if result.get("ok"):
            result_errors = list(result.get("errors", []))
            merged_errors = list(all_errors)
            _append_unique(merged_errors, result_errors)
            result["errors"] = merged_errors
            return result

        fallback_model = result.get("fallback_model")
        if isinstance(fallback_model, str) and fallback_model and fallback_model != model_name:
            model_name = _normalize_model_name(fallback_model)
            if engine == "auto":
                if model_name in LARGE_MODELS:
                    attempts = ["whisper-cpp"]
                else:
                    attempts = ["faster-whisper", "whisper-cpp"]
                idx = 0
            continue

        fatal_error = result.get("fatal_error")
        _append_unique(all_errors, list(result.get("errors", [])))
        if fatal_error:
            return _result(
                False,
                "none",
                errors=all_errors,
                resolved_model=str(last_meta.get("resolved_model") or model_name),
                decode_params=last_meta.get("decode_params"),  # type: ignore[arg-type]
                whispercpp_model_path=last_meta.get("whispercpp_model_path"),  # type: ignore[arg-type]
                fatal_error=str(fatal_error),
                model_auto_downloaded=bool(last_meta.get("model_auto_downloaded", False)),
                model_download_url=last_meta.get("model_download_url"),  # type: ignore[arg-type]
                model_download_bytes=last_meta.get("model_download_bytes"),  # type: ignore[arg-type]
                model_download_seconds=last_meta.get("model_download_seconds"),  # type: ignore[arg-type]
            )

    return _result(
        False,
        "none",
        errors=all_errors,
        resolved_model=str(last_meta.get("resolved_model") or model_name),
        decode_params=last_meta.get("decode_params"),  # type: ignore[arg-type]
        whispercpp_model_path=last_meta.get("whispercpp_model_path"),  # type: ignore[arg-type]
        model_auto_downloaded=bool(last_meta.get("model_auto_downloaded", False)),
        model_download_url=last_meta.get("model_download_url"),  # type: ignore[arg-type]
        model_download_bytes=last_meta.get("model_download_bytes"),  # type: ignore[arg-type]
        model_download_seconds=last_meta.get("model_download_seconds"),  # type: ignore[arg-type]
    )
