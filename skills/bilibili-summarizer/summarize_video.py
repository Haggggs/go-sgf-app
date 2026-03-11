#!/usr/bin/env python3
"""Bilibili video summarizer with multi-stage fallback.

Pipeline:
1) Official Bilibili APIs for metadata
2) AI subtitle (ai-zh) via yt-dlp
3) Local offline ASR (engine configurable, whisper-cpp preferred for large-v3 family)
4) Danmaku-only fallback
"""

from __future__ import annotations

import argparse
import datetime as dt
import gzip
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import textwrap
import time
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET
from collections import Counter
from pathlib import Path
from typing import Any, Dict, List, Optional, Tuple


class ErrorCode:
    NO_BVID = "E_NO_BVID"
    YTDLP_MISSING = "E_YTDLP_MISSING"
    FFMPEG_MISSING = "E_FFMPEG_MISSING"
    NO_AI_SUBTITLE = "E_NO_AI_SUBTITLE"
    COOKIE_EXPIRED = "E_COOKIE_EXPIRED"
    AUDIO_DOWNLOAD_FAILED = "E_AUDIO_DOWNLOAD_FAILED"
    LOCAL_ASR_MISSING = "E_LOCAL_ASR_MISSING"
    LOCAL_ASR_FAILED = "E_LOCAL_ASR_FAILED"
    DANMAKU_FETCH_FAILED = "E_DANMAKU_FETCH_FAILED"
    METADATA_API_FAILED = "E_METADATA_API_FAILED"
    WHISPERCPP_MODEL_MISSING = "E_WHISPERCPP_MODEL_MISSING"
    MODEL_DOWNLOAD_FAILED = "E_MODEL_DOWNLOAD_FAILED"
    MODEL_CHECKSUM_MISMATCH = "E_MODEL_CHECKSUM_MISMATCH"


ASR_MODEL_CHOICES = ["tiny", "base", "small", "large-v3", "large-v3-turbo"]
LOCAL_ASR_ENGINE_CHOICES = ["auto", "faster-whisper", "whisper-cpp"]
MODEL_MISSING_POLICY_CHOICES = ["auto-download", "error", "fallback-base", "fallback-danmaku"]
SPEED_CAP_POLICY_CHOICES = ["hard", "soft", "advisory"]
DEDUPE_POLICY_CHOICES = ["off", "medium", "strong"]
HARD_FAIL_ASR_ERRORS = {
    ErrorCode.WHISPERCPP_MODEL_MISSING,
    ErrorCode.MODEL_DOWNLOAD_FAILED,
    ErrorCode.MODEL_CHECKSUM_MISMATCH,
}


def str2bool(value: str) -> bool:
    v = value.strip().lower()
    if v in {"1", "true", "yes", "y", "on"}:
        return True
    if v in {"0", "false", "no", "n", "off"}:
        return False
    raise argparse.ArgumentTypeError(f"Invalid bool value: {value}")


def sanitize_filename(name: str) -> str:
    cleaned = re.sub(r"[\\/:*?\"<>|]", "_", name)
    cleaned = re.sub(r"\s+", " ", cleaned).strip().strip(".")
    if not cleaned:
        cleaned = "untitled"
    return cleaned[:120]


def format_duration(seconds: Optional[float]) -> str:
    if seconds is None:
        return "未知"
    sec = int(round(float(seconds)))
    h = sec // 3600
    m = (sec % 3600) // 60
    s = sec % 60
    if h > 0:
        return f"{h:02d}:{m:02d}:{s:02d}"
    return f"{m:02d}:{s:02d}"


def split_sentences(text: str) -> List[str]:
    normalized = re.sub(r"\s+", " ", text).strip()
    if not normalized:
        return []
    parts = re.split(r"(?<=[。！？!?；;])", normalized)
    out: List[str] = []
    for part in parts:
        p = part.strip()
        if len(p) >= 8:
            out.append(p)
    return out


def uniq_keep_order(items: List[str]) -> List[str]:
    seen = set()
    out: List[str] = []
    for item in items:
        if item not in seen:
            seen.add(item)
            out.append(item)
    return out


class BilibiliSummarizer:
    def __init__(
        self,
        output_dir: Path,
        asr_backend: str = "local",
        asr_model: str = "base",
        local_asr_engine: str = "auto",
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
        speed_target_seconds: int = 300,
        speed_cap_policy: str = "soft",
        dedupe_policy: str = "medium",
        lang: str = "zh",
        allow_danmaku_fallback: bool = True,
        debug: bool = False,
    ):
        self.output_dir = output_dir
        self.output_dir.mkdir(parents=True, exist_ok=True)

        self.asr_backend = asr_backend
        self.asr_model = asr_model
        self.local_asr_engine = local_asr_engine
        self.whispercpp_model_path = whispercpp_model_path
        self.whispercpp_beam_size = max(1, int(whispercpp_beam_size))
        self.whispercpp_best_of = max(1, int(whispercpp_best_of))
        self.whispercpp_no_gpu = bool(whispercpp_no_gpu)
        self.whispercpp_vad = bool(whispercpp_vad)
        self.whispercpp_no_speech_thold = max(0.0, min(1.0, float(whispercpp_no_speech_thold)))
        self.whispercpp_suppress_nst = bool(whispercpp_suppress_nst)
        self.whispercpp_no_fallback = bool(whispercpp_no_fallback)
        self.model_missing_policy = (
            model_missing_policy if model_missing_policy in MODEL_MISSING_POLICY_CHOICES else "auto-download"
        )
        self.model_download_timeout = max(60, int(model_download_timeout))
        self.model_download_retries = max(0, int(model_download_retries))
        self.model_cache_dir = str(Path(model_cache_dir).expanduser()) if model_cache_dir else str(
            Path.home() / ".cache" / "whisper" / "models"
        )
        self.model_download_base_url = model_download_base_url.rstrip("/")
        self.speed_target_seconds = max(1, int(speed_target_seconds))
        self.speed_cap_policy = speed_cap_policy if speed_cap_policy in SPEED_CAP_POLICY_CHOICES else "soft"
        self.dedupe_policy = dedupe_policy if dedupe_policy in DEDUPE_POLICY_CHOICES else "medium"
        self.lang = lang
        self.allow_danmaku_fallback = allow_danmaku_fallback
        self.debug = debug

        self.cookie_file = self._find_cookie_file()
        self.errors: List[str] = []
        self.used_cookie = False

        self.request_headers = {
            "User-Agent": (
                "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) "
                "AppleWebKit/537.36 (KHTML, like Gecko) "
                "Chrome/131.0.0.0 Safari/537.36"
            ),
            "Accept": "application/json,text/html,application/xhtml+xml",
            "Accept-Encoding": "gzip, deflate",
        }

    def _log(self, message: str) -> None:
        print(message)

    def _debug(self, message: str) -> None:
        if self.debug:
            print(f"[debug] {message}")

    def _add_error(self, code: str) -> None:
        self.errors.append(code)
        self.errors = uniq_keep_order(self.errors)

    def _find_cookie_file(self) -> Optional[Path]:
        possible = [
            Path(__file__).parent / "cookies.txt",
            Path.home() / ".config" / "bilibili" / "cookies.txt",
            Path.home() / "Downloads" / "bilibili_videos" / "cookies.txt",
        ]
        for path in possible:
            if path.exists() and path.is_file():
                return path
        return None

    def _resolve_url(self, url: str) -> str:
        req = urllib.request.Request(url, headers=self.request_headers)
        with urllib.request.urlopen(req, timeout=20) as resp:
            return resp.geturl()

    def _run_cmd(self, cmd: List[str], use_cookie: bool = False) -> subprocess.CompletedProcess:
        self._debug(f"run: {' '.join(cmd)}")
        if use_cookie:
            self.used_cookie = True
        proc = subprocess.run(cmd, capture_output=True, text=True)
        stderr_text = (proc.stderr or "") + "\n" + (proc.stdout or "")
        if use_cookie and proc.returncode != 0:
            low = stderr_text.lower()
            if "invalid cookies" in low or "cookie" in low and "expired" in low:
                self._add_error(ErrorCode.COOKIE_EXPIRED)
        if use_cookie and proc.returncode == 0:
            low = stderr_text.lower()
            if "only available when logged in" in low:
                self._add_error(ErrorCode.COOKIE_EXPIRED)
        return proc

    def _fetch_json(self, url: str) -> Optional[Dict[str, Any]]:
        try:
            req = urllib.request.Request(url, headers=self.request_headers)
            with urllib.request.urlopen(req, timeout=20) as resp:
                raw = resp.read()
                encoding = (resp.headers.get("Content-Encoding") or "").lower()
                if encoding == "gzip":
                    raw = gzip.decompress(raw)
                text = raw.decode("utf-8", errors="ignore")
            return json.loads(text)
        except Exception as exc:  # pragma: no cover - network dependent
            self._debug(f"fetch_json failed for {url}: {exc}")
            return None

    def _get_yt_info(self, video_url: str, use_cookie: bool = False) -> Optional[Dict[str, Any]]:
        if not shutil.which("yt-dlp"):
            self._add_error(ErrorCode.YTDLP_MISSING)
            return None

        cmd = ["yt-dlp", "-J", "--skip-download", "--no-playlist", video_url]
        if use_cookie and self.cookie_file:
            cmd[1:1] = ["--cookies", str(self.cookie_file)]

        proc = self._run_cmd(cmd, use_cookie=use_cookie)
        if proc.returncode != 0:
            self._debug(f"yt-dlp info failed: {(proc.stderr or proc.stdout or '').strip()}")
            return None
        try:
            return json.loads(proc.stdout)
        except json.JSONDecodeError:
            self._debug("yt-dlp output is not valid JSON")
            return None

    def extract_bvid(self, input_value: str) -> Optional[str]:
        match = re.search(r"BV[0-9A-Za-z]{10}", input_value)
        if match:
            return match.group(0)

        if input_value.startswith("http"):
            try:
                final_url = self._resolve_url(input_value)
                match = re.search(r"BV[0-9A-Za-z]{10}", final_url)
                if match:
                    return match.group(0)
            except Exception as exc:  # pragma: no cover - network dependent
                self._debug(f"resolve url failed: {exc}")

            yt_info = self._get_yt_info(input_value, use_cookie=False)
            if yt_info and isinstance(yt_info.get("id"), str):
                bvid = yt_info["id"]
                if bvid.startswith("BV"):
                    return bvid

        return None

    def _info_has_ai_subtitle(self, info: Dict[str, Any]) -> bool:
        subtitles = info.get("subtitles") or {}
        if isinstance(subtitles, dict) and "ai-zh" in subtitles:
            return True

        auto_caps = info.get("automatic_captions") or {}
        if isinstance(auto_caps, dict) and "ai-zh" in auto_caps:
            return True

        return False

    def probe_ai_subtitle(self, video_url: str) -> bool:
        info = self._get_yt_info(video_url, use_cookie=False)
        if info and self._info_has_ai_subtitle(info):
            return True

        if self.cookie_file:
            info_cookie = self._get_yt_info(video_url, use_cookie=True)
            if info_cookie and self._info_has_ai_subtitle(info_cookie):
                return True

        self._add_error(ErrorCode.NO_AI_SUBTITLE)
        return False

    def download_ai_subtitle(self, video_url: str, bvid: str, temp_dir: Path) -> Optional[Path]:
        if not shutil.which("yt-dlp"):
            self._add_error(ErrorCode.YTDLP_MISSING)
            return None

        output_tpl = str(temp_dir / "%(id)s.%(ext)s")
        base_cmd = [
            "yt-dlp",
            "--skip-download",
            "--write-subs",
            "--sub-langs",
            "ai-zh",
            "--convert-subs",
            "srt",
            "--no-playlist",
            "-o",
            output_tpl,
            video_url,
        ]

        attempts: List[Tuple[List[str], bool]] = []
        if self.cookie_file:
            cmd_cookie = base_cmd[:]
            cmd_cookie[1:1] = ["--cookies", str(self.cookie_file)]
            attempts.append((cmd_cookie, True))
        attempts.append((base_cmd, False))

        for cmd, use_cookie in attempts:
            proc = self._run_cmd(cmd, use_cookie=use_cookie)
            if proc.returncode != 0:
                continue

            candidates = sorted(temp_dir.glob(f"{bvid}*.srt"), key=lambda p: p.stat().st_mtime)
            if not candidates:
                candidates = sorted(temp_dir.glob("*.srt"), key=lambda p: p.stat().st_mtime)
            if candidates:
                return candidates[-1]

        return None

    def parse_srt(self, srt_file: Path) -> str:
        content = srt_file.read_text(encoding="utf-8", errors="ignore")
        lines = content.splitlines()
        text_lines: List[str] = []
        for line in lines:
            line = line.strip()
            if not line:
                continue
            if line.isdigit():
                continue
            if "-->" in line:
                continue
            text_lines.append(line)
        return "\n".join(text_lines).strip()

    def download_audio(self, video_url: str, bvid: str, temp_dir: Path) -> Optional[Path]:
        if not shutil.which("yt-dlp"):
            self._add_error(ErrorCode.YTDLP_MISSING)
            return None

        output_tpl = str(temp_dir / f"{bvid}.%(ext)s")
        base_cmd = [
            "yt-dlp",
            "--no-playlist",
            "-f",
            "30216/bestaudio/best",
            "-o",
            output_tpl,
            video_url,
        ]

        attempts: List[Tuple[List[str], bool]] = [(base_cmd, False)]
        if self.cookie_file:
            cmd_cookie = base_cmd[:]
            cmd_cookie[1:1] = ["--cookies", str(self.cookie_file)]
            attempts.append((cmd_cookie, True))

        for cmd, use_cookie in attempts:
            proc = self._run_cmd(cmd, use_cookie=use_cookie)
            if proc.returncode != 0:
                continue
            files = [
                p
                for p in temp_dir.glob(f"{bvid}.*")
                if p.suffix.lower() in {".m4a", ".webm", ".mp3", ".wav", ".opus"}
            ]
            if files:
                return max(files, key=lambda p: p.stat().st_mtime)

        self._add_error(ErrorCode.AUDIO_DOWNLOAD_FAILED)
        return None

    def convert_to_wav(self, input_audio: Path, output_wav: Path) -> bool:
        if not shutil.which("ffmpeg"):
            self._add_error(ErrorCode.FFMPEG_MISSING)
            return False

        cmd = [
            "ffmpeg",
            "-y",
            "-i",
            str(input_audio),
            "-ac",
            "1",
            "-ar",
            "16000",
            str(output_wav),
        ]
        proc = self._run_cmd(cmd)
        return proc.returncode == 0 and output_wav.exists()

    def transcribe_local(self, wav_path: Path) -> Dict[str, Any]:
        script_dir = Path(__file__).resolve().parent
        if str(script_dir) not in sys.path:
            sys.path.insert(0, str(script_dir))

        try:
            import local_asr  # type: ignore
        except Exception:
            self._add_error(ErrorCode.LOCAL_ASR_MISSING)
            return {
                "ok": False,
                "text": None,
                "backend": None,
                "asr_model_resolved": self.asr_model,
                "decode_params": {},
                "whispercpp_model_path": self.whispercpp_model_path,
                "fatal_error": None,
                "model_auto_downloaded": False,
                "model_download_url": None,
                "model_download_bytes": None,
                "model_download_seconds": None,
            }

        result = local_asr.transcribe_audio(
            wav_path,
            model=self.asr_model,
            lang=self.lang,
            debug=self.debug,
            engine=self.local_asr_engine,
            whispercpp_model_path=self.whispercpp_model_path,
            whispercpp_beam_size=self.whispercpp_beam_size,
            whispercpp_best_of=self.whispercpp_best_of,
            whispercpp_no_gpu=self.whispercpp_no_gpu,
            whispercpp_vad=self.whispercpp_vad,
            whispercpp_no_speech_thold=self.whispercpp_no_speech_thold,
            whispercpp_suppress_nst=self.whispercpp_suppress_nst,
            whispercpp_no_fallback=self.whispercpp_no_fallback,
            model_missing_policy=self.model_missing_policy,
            model_download_timeout=self.model_download_timeout,
            model_download_retries=self.model_download_retries,
            model_cache_dir=self.model_cache_dir,
            model_download_base_url=self.model_download_base_url,
        )

        local_meta = {
            "asr_model_resolved": str(result.get("resolved_model") or self.asr_model),
            "decode_params": result.get("decode_params") or {},
            "whispercpp_model_path": result.get("whispercpp_model_path") or self.whispercpp_model_path,
            "fatal_error": result.get("fatal_error"),
            "model_auto_downloaded": bool(result.get("model_auto_downloaded", False)),
            "model_download_url": result.get("model_download_url"),
            "model_download_bytes": result.get("model_download_bytes"),
            "model_download_seconds": result.get("model_download_seconds"),
        }

        error_texts = [str(x) for x in result.get("errors", [])]
        for code in HARD_FAIL_ASR_ERRORS:
            if code in error_texts:
                self._add_error(code)

        if not result.get("ok"):
            fatal_error = result.get("fatal_error")
            if fatal_error in HARD_FAIL_ASR_ERRORS:
                self._add_error(str(fatal_error))
                return {
                    "ok": False,
                    "text": None,
                    "backend": str(result.get("backend") or "none"),
                    **local_meta,
                }

            combined = " ".join(str(x) for x in result.get("errors", []))
            low = combined.lower()
            if (
                "not installed" in low
                or "not found" in low
                or "model file not found" in low
            ):
                self._add_error(ErrorCode.LOCAL_ASR_MISSING)
            else:
                self._add_error(ErrorCode.LOCAL_ASR_FAILED)
            return {
                "ok": False,
                "text": None,
                "backend": str(result.get("backend") or "none"),
                **local_meta,
            }

        text = str(result.get("text") or "").strip()
        backend = str(result.get("backend") or "local")
        if not text:
            self._add_error(ErrorCode.LOCAL_ASR_FAILED)
            return {
                "ok": False,
                "text": None,
                "backend": backend,
                **local_meta,
            }
        return {
            "ok": True,
            "text": text,
            "backend": backend,
            **local_meta,
        }

    def _compute_repetition_metrics(self, transcript_text: str) -> Dict[str, int]:
        lines = [ln.strip() for ln in transcript_text.splitlines() if ln.strip()]
        if not lines:
            return {
                "line_count": 0,
                "repeat_lines_ge5": 0,
                "repeat_tokens_ge5": 0,
                "max_repeat_count": 0,
            }

        counts = Counter(lines)
        repeat_lines_ge5 = sum(1 for v in counts.values() if v >= 5)
        repeat_tokens_ge5 = sum(v for v in counts.values() if v >= 5)
        max_repeat_count = max(counts.values())
        return {
            "line_count": len(lines),
            "repeat_lines_ge5": repeat_lines_ge5,
            "repeat_tokens_ge5": repeat_tokens_ge5,
            "max_repeat_count": max_repeat_count,
        }

    def _is_noise_like_short_line(self, line: str) -> bool:
        alnum_or_cjk = re.findall(r"[A-Za-z0-9\u4e00-\u9fff]", line)
        return len(alnum_or_cjk) <= 1

    def _dedupe_transcript(self, transcript_text: str, policy: str) -> Tuple[str, Dict[str, int]]:
        policy_value = policy if policy in DEDUPE_POLICY_CHOICES else "medium"
        actions = {"consecutive_collapsed": 0, "global_trimmed": 0}
        if policy_value == "off":
            return transcript_text.strip(), actions

        raw_lines = [ln.strip() for ln in transcript_text.splitlines() if ln.strip()]
        if not raw_lines:
            return "", actions

        deduped_consecutive: List[str] = []
        prev: Optional[str] = None
        for line in raw_lines:
            if line == prev:
                actions["consecutive_collapsed"] += 1
                continue
            deduped_consecutive.append(line)
            prev = line

        short_limit = 3 if policy_value == "medium" else 1
        noise_limit = 2 if policy_value == "medium" else 1
        seen: Counter[str] = Counter()
        final_lines: List[str] = []
        for line in deduped_consecutive:
            seen[line] += 1
            is_short = len(line) <= 14
            is_noise = self._is_noise_like_short_line(line)
            limit: Optional[int] = None
            if is_noise:
                limit = noise_limit
            elif is_short:
                limit = short_limit

            if limit is not None and seen[line] > limit:
                actions["global_trimmed"] += 1
                continue
            final_lines.append(line)

        return "\n".join(final_lines).strip(), actions

    def fetch_danmaku(self, cid: int) -> List[Dict[str, Any]]:
        url = f"https://comment.bilibili.com/{cid}.xml"
        xml_text: Optional[str] = None

        # Prefer curl --compressed because this endpoint may return compressed payloads
        # that are not always labeled consistently across environments.
        if shutil.which("curl"):
            proc = self._run_cmd(["curl", "-s", "--compressed", url])
            candidate = (proc.stdout or "").strip()
            if proc.returncode == 0 and candidate.startswith("<?xml"):
                xml_text = candidate

        try:
            if xml_text is None:
                req = urllib.request.Request(url, headers=self.request_headers)
                with urllib.request.urlopen(req, timeout=20) as resp:
                    raw = resp.read()
                    enc = (resp.headers.get("Content-Encoding") or "").lower()
                    if enc == "gzip":
                        raw = gzip.decompress(raw)
                    text = raw.decode("utf-8", errors="ignore")
                    if text.lstrip().startswith("<?xml"):
                        xml_text = text
                    else:
                        # Some responses are gzip-compressed without proper headers.
                        raw2 = gzip.decompress(raw)
                        text2 = raw2.decode("utf-8", errors="ignore")
                        if text2.lstrip().startswith("<?xml"):
                            xml_text = text2

            if xml_text is None:
                raise ValueError("danmaku xml payload is unavailable")

            root = ET.fromstring(xml_text.lstrip("\ufeff"))
            comments: List[Dict[str, Any]] = []
            for item in root.findall("d"):
                msg = (item.text or "").strip()
                if not msg:
                    continue
                p_raw = item.attrib.get("p", "")
                p_parts = p_raw.split(",")
                sec = 0.0
                if p_parts:
                    try:
                        sec = float(p_parts[0])
                    except ValueError:
                        sec = 0.0
                comments.append({"time": sec, "text": msg})

            comments.sort(key=lambda x: x["time"])
            return comments
        except Exception as exc:  # pragma: no cover - network dependent
            self._debug(f"fetch_danmaku failed: {exc}")
            self._add_error(ErrorCode.DANMAKU_FETCH_FAILED)
            return []

    def build_danmaku_transcript(self, comments: List[Dict[str, Any]]) -> Tuple[str, Dict[str, Any]]:
        if not comments:
            return "", {"count": 0}

        picked = comments
        max_rows = 450
        if len(comments) > max_rows:
            step = len(comments) / max_rows
            sampled: List[Dict[str, Any]] = []
            idx = 0.0
            while int(idx) < len(comments) and len(sampled) < max_rows:
                sampled.append(comments[int(idx)])
                idx += step
            picked = sampled

        def ts(sec: float) -> str:
            sec_i = int(max(0, sec))
            return f"{sec_i // 60:02d}:{sec_i % 60:02d}"

        lines = [f"[{ts(item['time'])}] {item['text']}" for item in picked]

        positive_words = ["好", "喜欢", "感动", "神", "精彩", "爆了", "震撼", "舒服"]
        negative_words = ["烂", "拖沓", "难受", "尴尬", "降分", "不行", "雷", "失望"]
        joined = "\n".join(x["text"] for x in comments)
        pos_hits = sum(joined.count(word) for word in positive_words)
        neg_hits = sum(joined.count(word) for word in negative_words)

        top_comments = Counter(x["text"] for x in comments if len(x["text"]) <= 30).most_common(8)
        insight = {
            "count": len(comments),
            "sampled_count": len(picked),
            "positive_hits": pos_hits,
            "negative_hits": neg_hits,
            "top_comments": [{"text": t, "count": c} for t, c in top_comments],
        }

        return "\n".join(lines), insight

    def fetch_metadata(self, bvid: str, video_url: str) -> Dict[str, Any]:
        metadata: Dict[str, Any] = {
            "bvid": bvid,
            "title": bvid,
            "desc": "",
            "owner_name": "未知",
            "duration": None,
            "aid": None,
            "cid": None,
            "stat": {},
            "tags": [],
            "view_points": [],
            "fetched_at": dt.datetime.now().isoformat(),
        }

        api_ok = True

        view_url = f"https://api.bilibili.com/x/web-interface/view?bvid={urllib.parse.quote(bvid)}"
        view_json = self._fetch_json(view_url)
        if not view_json or view_json.get("code") != 0:
            api_ok = False
        else:
            data = view_json.get("data") or {}
            metadata["title"] = data.get("title") or metadata["title"]
            metadata["desc"] = data.get("desc") or ""
            owner = data.get("owner") or {}
            metadata["owner_name"] = owner.get("name") or metadata["owner_name"]
            metadata["duration"] = data.get("duration")
            metadata["aid"] = data.get("aid")
            metadata["cid"] = data.get("cid")
            metadata["stat"] = data.get("stat") or {}

        if not metadata.get("cid"):
            page_url = f"https://api.bilibili.com/x/player/pagelist?bvid={urllib.parse.quote(bvid)}"
            page_json = self._fetch_json(page_url)
            if page_json and page_json.get("code") == 0:
                arr = page_json.get("data") or []
                if arr:
                    page0 = arr[0]
                    metadata["cid"] = page0.get("cid")
                    if not metadata.get("duration"):
                        metadata["duration"] = page0.get("duration")
            else:
                api_ok = False

        if metadata.get("cid"):
            v2_url = (
                "https://api.bilibili.com/x/player/v2?"
                f"bvid={urllib.parse.quote(bvid)}&cid={metadata['cid']}"
            )
            v2_json = self._fetch_json(v2_url)
            if v2_json and v2_json.get("code") == 0:
                v2_data = v2_json.get("data") or {}
                metadata["view_points"] = v2_data.get("view_points") or []
            else:
                api_ok = False

        tag_url = f"https://api.bilibili.com/x/tag/archive/tags?bvid={urllib.parse.quote(bvid)}"
        tag_json = self._fetch_json(tag_url)
        if tag_json and tag_json.get("code") == 0:
            tag_data = tag_json.get("data") or []
            metadata["tags"] = [item.get("tag_name") for item in tag_data if item.get("tag_name")]
        else:
            api_ok = False

        if not api_ok:
            self._add_error(ErrorCode.METADATA_API_FAILED)

        yt_info = self._get_yt_info(video_url, use_cookie=False)
        if yt_info:
            if not metadata.get("title") or metadata["title"] == bvid:
                metadata["title"] = yt_info.get("title") or metadata["title"]
            if not metadata.get("duration"):
                metadata["duration"] = yt_info.get("duration")
            if not metadata.get("cid"):
                cid = yt_info.get("cid")
                if cid is not None:
                    metadata["cid"] = cid

        return metadata

    def build_highlights(self, transcript_text: str, metadata: Dict[str, Any]) -> List[str]:
        sentences = split_sentences(transcript_text)
        if not sentences:
            return []

        groups = {
            "剧情争议": ["剧情", "争议", "被诟病", "逻辑", "节奏", "拖沓"],
            "观感优势": ["观影", "体验", "爽", "震撼", "精彩", "演出"],
            "角色关系": ["角色", "关系", "成长", "共鸣", "情感"],
            "音乐舞台": ["音乐", "live", "舞台", "作画", "配乐"],
        }

        picks: List[str] = []
        for _, kws in groups.items():
            found = None
            for sent in sentences:
                if any(k in sent for k in kws):
                    found = sent
                    break
            if found:
                picks.append(found)

        if len(picks) < 6:
            extras = sorted(sentences, key=len, reverse=True)
            for sent in extras:
                if sent not in picks:
                    picks.append(sent)
                if len(picks) >= 6:
                    break

        return picks[:6]

    def make_summary_md(
        self,
        metadata: Dict[str, Any],
        transcript_text: str,
        diagnostics: Dict[str, Any],
        danmaku_insight: Optional[Dict[str, Any]] = None,
    ) -> str:
        title = metadata.get("title") or metadata.get("bvid")
        owner = metadata.get("owner_name") or "未知"
        duration = format_duration(metadata.get("duration"))
        bvid = metadata.get("bvid")
        desc = metadata.get("desc") or ""
        tags = metadata.get("tags") or []
        view_points = metadata.get("view_points") or []
        stat = metadata.get("stat") or {}

        subtitle_source = diagnostics.get("subtitle_source", "none")
        confidence = diagnostics.get("confidence", "low")
        fatal_error = diagnostics.get("fatal_error")

        source_map = {
            "ai_subtitle": "AI字幕",
            "local_asr": "本地离线ASR",
            "danmaku_only": "弹幕回退",
            "none": "无可用文本来源",
        }

        lines: List[str] = []
        lines.append(f"# 视频总结：{title}")
        lines.append("")
        lines.append("## 1. 视频概览")
        lines.append("")
        lines.append(f"- 标题: {title}")
        lines.append(f"- UP主: {owner}")
        lines.append(f"- BV号: {bvid}")
        lines.append(f"- 时长: {duration}")
        lines.append(f"- 文本来源: {source_map.get(subtitle_source, subtitle_source)}")
        lines.append(f"- 置信度: {confidence}")
        if desc:
            lines.append(f"- 简介: {desc}")
        if tags:
            lines.append(f"- 标签: {', '.join(tags)}")

        if stat:
            lines.append("")
            lines.append("## 2. 互动数据")
            lines.append("")
            lines.append(
                f"- 播放: {stat.get('view', '未知')} | 点赞: {stat.get('like', '未知')} | "
                f"投币: {stat.get('coin', '未知')} | 收藏: {stat.get('favorite', '未知')}"
            )
            lines.append(
                f"- 弹幕: {stat.get('danmaku', '未知')} | 评论: {stat.get('reply', '未知')} | 分享: {stat.get('share', '未知')}"
            )

        if view_points:
            lines.append("")
            lines.append("## 3. 内容结构（官方章节）")
            lines.append("")
            for vp in view_points:
                start = format_duration(vp.get("from"))
                end = format_duration(vp.get("to"))
                content = vp.get("content") or "未命名章节"
                lines.append(f"- {start} - {end}: {content}")

        lines.append("")
        lines.append("## 4. 核心问题聚焦")
        lines.append("")

        if bvid == "BV1pFFCzGE4m":
            lines.append("- 重点问题: 剧情被诟病的情况下，作品为何仍能征服观众。")
            lines.append("- 证据顺序: 转录文本/字幕 > 官方简介与标签 > 弹幕情绪。")
        else:
            lines.append("- 重点问题: 根据标题与正文自动识别核心争议与亮点。")

        if fatal_error:
            lines.append("")
            lines.append("## 5. 终止原因")
            lines.append("")
            lines.append(f"- 本次流程已终止: {fatal_error}")
            lines.append("- 原因: 指定大模型缺失/下载失败/校验失败，已按策略停止并禁止弹幕回退。")

        elif subtitle_source in {"ai_subtitle", "local_asr"} and transcript_text.strip():
            highlights = self.build_highlights(transcript_text, metadata)
            lines.append("")
            lines.append("## 5. 自动提取要点")
            lines.append("")
            if highlights:
                for item in highlights:
                    lines.append(f"- {item}")
            else:
                lines.append("- 转录文本可用，但未提取到高置信重点句。")

            preview = transcript_text.strip().splitlines()[:10]
            lines.append("")
            lines.append("## 6. 转录片段（前10行）")
            lines.append("")
            for p in preview:
                lines.append(f"- {p}")

        elif subtitle_source == "danmaku_only":
            lines.append("")
            lines.append("## 5. 弹幕观众反应摘要（非剧情全文）")
            lines.append("")
            if danmaku_insight:
                lines.append(
                    f"- 弹幕总量: {danmaku_insight.get('count', 0)}，抽样行数: {danmaku_insight.get('sampled_count', 0)}"
                )
                lines.append(
                    f"- 情绪命中: 正向 {danmaku_insight.get('positive_hits', 0)}，负向 {danmaku_insight.get('negative_hits', 0)}"
                )
                top_comments = danmaku_insight.get("top_comments") or []
                if top_comments:
                    lines.append("- 高频弹幕:")
                    for row in top_comments[:6]:
                        lines.append(f"  - {row.get('text')} (x{row.get('count')})")

            preview = transcript_text.strip().splitlines()[:12]
            if preview:
                lines.append("- 抽样弹幕片段:")
                for p in preview:
                    lines.append(f"  - {p}")

        else:
            lines.append("- 当前未拿到可用文本来源，建议安装本地ASR依赖后重试。")

        lines.append("")
        lines.append("## 7. 置信度声明")
        lines.append("")
        lines.append(f"- 文本来源: {source_map.get(subtitle_source, subtitle_source)}")
        lines.append("- 说明: 本报告由规则提取生成，不等价于人工逐字校对。")
        if subtitle_source == "danmaku_only":
            lines.append("- 注意: 仅弹幕模式用于观众反应，不代表完整剧情转录。")

        lines.append("")
        lines.append("## 8. 诊断")
        lines.append("")
        lines.append(f"- 错误码: {', '.join(diagnostics.get('errors', [])) or '无'}")
        lines.append(f"- 致命错误: {fatal_error or '无'}")
        lines.append(f"- 使用Cookie: {diagnostics.get('used_cookie', False)}")
        lines.append(f"- 生成时间: {dt.datetime.now().isoformat()}")

        return "\n".join(lines).rstrip() + "\n"

    def summarize(self, input_value: str) -> Dict[str, Any]:
        if not shutil.which("yt-dlp"):
            self._add_error(ErrorCode.YTDLP_MISSING)
            raise RuntimeError("yt-dlp 未安装，请先安装: pip install yt-dlp")

        bvid = self.extract_bvid(input_value)
        if not bvid:
            self._add_error(ErrorCode.NO_BVID)
            raise RuntimeError("无法从输入中提取BV号")

        self._log(f"BV号: {bvid}")
        video_url = f"https://www.bilibili.com/video/{bvid}/"

        metadata = self.fetch_metadata(bvid=bvid, video_url=video_url)
        title = sanitize_filename(metadata.get("title") or bvid)

        transcript_text = ""
        subtitle_source = "none"
        danmaku_insight: Dict[str, Any] = {}
        asr_backend_detail: Optional[str] = None
        asr_model_resolved: str = self.asr_model
        decode_params: Dict[str, Any] = {}
        whispercpp_model_path_used: Optional[str] = self.whispercpp_model_path
        model_auto_downloaded = False
        model_download_url: Optional[str] = None
        model_download_bytes: Optional[int] = None
        model_download_seconds: Optional[float] = None
        asr_elapsed_seconds: Optional[float] = None
        fatal_error: Optional[str] = None
        effective_dedupe_policy = self.dedupe_policy
        dedupe_actions = {"consecutive_collapsed": 0, "global_trimmed": 0}
        repetition_metrics = {
            "line_count": 0,
            "repeat_lines_ge5": 0,
            "repeat_tokens_ge5": 0,
            "max_repeat_count": 0,
        }
        quality_flags: List[str] = []
        speed_target_met: Optional[bool] = None

        with tempfile.TemporaryDirectory(prefix=f"bili_{bvid}_") as temp_str:
            temp_dir = Path(temp_str)

            # Stage 1: AI subtitle
            has_ai_subtitle = self.probe_ai_subtitle(video_url)
            if has_ai_subtitle:
                srt_path = self.download_ai_subtitle(video_url, bvid, temp_dir)
                if srt_path:
                    parsed = self.parse_srt(srt_path)
                    if parsed:
                        transcript_text = parsed
                        subtitle_source = "ai_subtitle"

            # Stage 2: Local ASR
            if subtitle_source == "none" and self.asr_backend == "local":
                audio_path = self.download_audio(video_url, bvid, temp_dir)
                if audio_path:
                    wav_path = temp_dir / f"{bvid}.16k.wav"
                    if self.convert_to_wav(audio_path, wav_path):
                        asr_started = time.perf_counter()
                        asr_result = self.transcribe_local(wav_path)
                        asr_elapsed_seconds = round(time.perf_counter() - asr_started, 3)
                        asr_model_resolved = str(asr_result.get("asr_model_resolved") or self.asr_model)
                        decode_params = dict(asr_result.get("decode_params") or {})
                        whispercpp_model_path_used = asr_result.get("whispercpp_model_path") or whispercpp_model_path_used
                        asr_backend_detail = str(asr_result.get("backend") or "none")
                        model_auto_downloaded = bool(asr_result.get("model_auto_downloaded", False)) or model_auto_downloaded
                        model_download_url = asr_result.get("model_download_url") or model_download_url
                        if asr_result.get("model_download_bytes") is not None:
                            model_download_bytes = int(asr_result.get("model_download_bytes"))
                        if asr_result.get("model_download_seconds") is not None:
                            model_download_seconds = float(asr_result.get("model_download_seconds"))
                        maybe_fatal = asr_result.get("fatal_error")
                        if maybe_fatal in HARD_FAIL_ASR_ERRORS:
                            fatal_error = str(maybe_fatal)

                        asr_text = asr_result.get("text")
                        if asr_result.get("ok") and asr_text:
                            transcript_text = str(asr_text)
                            subtitle_source = "local_asr"

            # Stage 3: Danmaku fallback
            if subtitle_source == "none" and self.allow_danmaku_fallback and not fatal_error:
                cid = metadata.get("cid")
                if cid:
                    comments = self.fetch_danmaku(int(cid))
                    if comments:
                        dan_text, insight = self.build_danmaku_transcript(comments)
                        if dan_text:
                            transcript_text = dan_text
                            subtitle_source = "danmaku_only"
                            danmaku_insight = insight

        if asr_elapsed_seconds is not None:
            speed_target_met = asr_elapsed_seconds <= self.speed_target_seconds
            if not speed_target_met:
                quality_flags.append("W_SPEED_TARGET_EXCEEDED")
                if self.speed_cap_policy == "soft" and effective_dedupe_policy == "off":
                    effective_dedupe_policy = "medium"

        if subtitle_source == "local_asr" and transcript_text.strip():
            transcript_text, dedupe_actions = self._dedupe_transcript(transcript_text, effective_dedupe_policy)

        repetition_metrics = self._compute_repetition_metrics(transcript_text)
        if repetition_metrics.get("max_repeat_count", 0) >= 20 or repetition_metrics.get("repeat_tokens_ge5", 0) >= 200:
            quality_flags.append("W_REPEAT_HEAVY")
        quality_flags = uniq_keep_order(quality_flags)

        confidence_map = {
            "ai_subtitle": "high",
            "local_asr": "medium",
            "danmaku_only": "low",
            "none": "low",
        }

        diagnostics: Dict[str, Any] = {
            "bvid": bvid,
            "subtitle_source": subtitle_source,
            "used_cookie": self.used_cookie,
            "errors": uniq_keep_order(self.errors),
            "confidence": confidence_map.get(subtitle_source, "low"),
            "asr_backend": self.asr_backend,
            "asr_model": self.asr_model,
            "asr_model_resolved": asr_model_resolved,
            "asr_backend_detail": asr_backend_detail,
            "decode_params": decode_params,
            "whispercpp_model_path": whispercpp_model_path_used,
            "local_asr_engine": self.local_asr_engine,
            "model_missing_policy": self.model_missing_policy,
            "model_auto_downloaded": model_auto_downloaded,
            "model_download_url": model_download_url,
            "model_download_bytes": model_download_bytes,
            "model_download_seconds": model_download_seconds,
            "fatal_error": fatal_error,
            "asr_elapsed_seconds": asr_elapsed_seconds,
            "speed_target_seconds": self.speed_target_seconds,
            "speed_cap_policy": self.speed_cap_policy,
            "speed_target_met": speed_target_met,
            "repetition_metrics": repetition_metrics,
            "dedupe_policy": effective_dedupe_policy,
            "dedupe_actions": dedupe_actions,
            "quality_flags": quality_flags,
            "lang": self.lang,
            "generated_at": dt.datetime.now().isoformat(),
        }

        summary_path = self.output_dir / f"总结视频-{title}.md"
        metadata_path = self.output_dir / f"{title}.metadata.json"
        transcript_path = self.output_dir / f"{title}.transcript.txt"
        diagnostics_path = self.output_dir / f"{title}.diagnostics.json"

        metadata_path.write_text(json.dumps(metadata, ensure_ascii=False, indent=2), encoding="utf-8")
        transcript_path.write_text(transcript_text or "", encoding="utf-8")
        diagnostics_path.write_text(json.dumps(diagnostics, ensure_ascii=False, indent=2), encoding="utf-8")

        summary_md = self.make_summary_md(
            metadata=metadata,
            transcript_text=transcript_text,
            diagnostics=diagnostics,
            danmaku_insight=danmaku_insight,
        )
        summary_path.write_text(summary_md, encoding="utf-8")

        return {
            "summary": summary_path,
            "metadata": metadata_path,
            "transcript": transcript_path,
            "diagnostics": diagnostics_path,
            "fatal_error": fatal_error,
        }



def build_arg_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Bilibili视频总结工具（多级回退）")
    parser.add_argument("video", help="B站视频URL、b23短链或BV号")
    parser.add_argument("--asr-backend", choices=["local", "off"], default="local")
    parser.add_argument("--asr-model", choices=ASR_MODEL_CHOICES, default="base")
    parser.add_argument(
        "--local-asr-engine",
        choices=LOCAL_ASR_ENGINE_CHOICES,
        default="auto",
        help="本地ASR引擎选择。auto在large-v3系列下优先whisper-cpp。",
    )
    parser.add_argument(
        "--whispercpp-model-path",
        default=None,
        help="显式指定 whisper-cpp 模型路径（优先于自动探测）",
    )
    parser.add_argument(
        "--whispercpp-beam-size",
        type=int,
        default=3,
        help="whisper-cpp beam size，默认 3（抗重复优先）",
    )
    parser.add_argument(
        "--whispercpp-best-of",
        type=int,
        default=1,
        help="whisper-cpp best-of，默认 1（抗重复优先）",
    )
    parser.add_argument(
        "--whispercpp-no-gpu",
        type=str2bool,
        default=False,
        help="是否禁用 whisper-cpp GPU/Metal（true/false）",
    )
    parser.add_argument(
        "--whispercpp-vad",
        type=str2bool,
        default=True,
        help="是否启用 whisper-cpp VAD（true/false），默认 true",
    )
    parser.add_argument(
        "--whispercpp-no-speech-thold",
        type=float,
        default=0.40,
        help="whisper-cpp no-speech-thold（0.0-1.0），默认 0.40",
    )
    parser.add_argument(
        "--whispercpp-suppress-nst",
        type=str2bool,
        default=True,
        help="是否启用 whisper-cpp suppress non-speech tokens（true/false），默认 true",
    )
    parser.add_argument(
        "--whispercpp-no-fallback",
        type=str2bool,
        default=True,
        help="是否禁用 whisper-cpp 温度回退（true/false），默认 true",
    )
    parser.add_argument(
        "--model-missing-policy",
        choices=MODEL_MISSING_POLICY_CHOICES,
        default="auto-download",
        help="缺少 whisper.cpp 模型时的处理策略",
    )
    parser.add_argument(
        "--model-download-timeout",
        type=int,
        default=1800,
        help="自动下载模型的单次超时秒数，默认 1800",
    )
    parser.add_argument(
        "--model-download-retries",
        type=int,
        default=2,
        help="自动下载模型重试次数，默认 2",
    )
    parser.add_argument(
        "--model-cache-dir",
        default=str(Path.home() / ".cache" / "whisper" / "models"),
        help="模型缓存目录，默认 ~/.cache/whisper/models",
    )
    parser.add_argument(
        "--model-download-base-url",
        default="https://huggingface.co/ggerganov/whisper.cpp/resolve/main",
        help="模型下载基础URL",
    )
    parser.add_argument(
        "--speed-target-seconds",
        type=int,
        default=300,
        help="速度目标秒数，默认 300（5分钟）",
    )
    parser.add_argument(
        "--speed-cap-policy",
        choices=SPEED_CAP_POLICY_CHOICES,
        default="soft",
        help="速度约束策略：hard|soft|advisory，默认 soft",
    )
    parser.add_argument(
        "--dedupe-policy",
        choices=DEDUPE_POLICY_CHOICES,
        default="medium",
        help="转录去重策略：off|medium|strong，默认 medium",
    )
    parser.add_argument("--lang", default="zh")
    parser.add_argument("--allow-danmaku-fallback", type=str2bool, default=True)
    parser.add_argument(
        "--output-dir",
        default=str(Path.home() / "Downloads" / "bilibili_summary"),
        help="输出目录，默认 ~/Downloads/bilibili_summary",
    )
    parser.add_argument("--debug", action="store_true")
    return parser


def main() -> int:
    parser = build_arg_parser()
    args = parser.parse_args()

    argv = sys.argv[1:]

    def provided(option: str) -> bool:
        return option in argv or any(arg.startswith(option + "=") for arg in argv)

    if args.asr_model == "large-v3-turbo":
        if not provided("--whispercpp-beam-size"):
            args.whispercpp_beam_size = 2
        if not provided("--whispercpp-best-of"):
            args.whispercpp_best_of = 1
        if not provided("--whispercpp-no-speech-thold"):
            args.whispercpp_no_speech_thold = 0.55
        if not provided("--whispercpp-suppress-nst"):
            args.whispercpp_suppress_nst = True
        if not provided("--whispercpp-no-fallback"):
            args.whispercpp_no_fallback = True
        if not provided("--whispercpp-vad"):
            args.whispercpp_vad = True

    summarizer = BilibiliSummarizer(
        output_dir=Path(args.output_dir).expanduser(),
        asr_backend=args.asr_backend,
        asr_model=args.asr_model,
        local_asr_engine=args.local_asr_engine,
        whispercpp_model_path=args.whispercpp_model_path,
        whispercpp_beam_size=args.whispercpp_beam_size,
        whispercpp_best_of=args.whispercpp_best_of,
        whispercpp_no_gpu=args.whispercpp_no_gpu,
        whispercpp_vad=args.whispercpp_vad,
        whispercpp_no_speech_thold=args.whispercpp_no_speech_thold,
        whispercpp_suppress_nst=args.whispercpp_suppress_nst,
        whispercpp_no_fallback=args.whispercpp_no_fallback,
        model_missing_policy=args.model_missing_policy,
        model_download_timeout=args.model_download_timeout,
        model_download_retries=args.model_download_retries,
        model_cache_dir=args.model_cache_dir,
        model_download_base_url=args.model_download_base_url,
        speed_target_seconds=args.speed_target_seconds,
        speed_cap_policy=args.speed_cap_policy,
        dedupe_policy=args.dedupe_policy,
        lang=args.lang,
        allow_danmaku_fallback=args.allow_danmaku_fallback,
        debug=args.debug,
    )

    try:
        outputs = summarizer.summarize(args.video)
    except Exception as exc:
        print(f"错误: {exc}")
        return 1

    print("\n输出文件:")
    print(f"- 总结: {outputs['summary']}")
    print(f"- 元信息: {outputs['metadata']}")
    print(f"- 转录: {outputs['transcript']}")
    print(f"- 诊断: {outputs['diagnostics']}")
    if outputs.get("fatal_error"):
        print(f"错误: 本次流程因致命错误终止 ({outputs['fatal_error']})")
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
