# B站视频总结器 (bilibili-summarizer)

支持无AI字幕视频的多级回退总结：

1. 官方API元信息（标题/简介/标签/统计/章节）
2. AI字幕 `ai-zh`（若可用）
3. 本地离线ASR（可选引擎：`auto|faster-whisper|whisper-cpp`）
4. 弹幕回退（仅观众反应，不冒充剧情全文）

针对 `large-v3` / `large-v3-turbo`：
- 默认缺模型策略为 `auto-download`
- 自动下载失败或校验失败会直接终止，不再静默回退弹幕

## 当前推荐（M 系芯片，5 分钟内优先）

- 引擎：`whisper-cpp`
- 模型：`large-v3-turbo`（速度优先）
- GPU：默认启用 Metal（`--whispercpp-no-gpu false`）
- 背景音乐默认启用抗重复配置：`VAD + no-speech-thold=0.55 + suppress-nst + no-fallback`

若追求极限准确率可切到 `large-v3`，但通常会超过 5 分钟目标。

## 依赖

### 必需

```bash
pip install yt-dlp
brew install ffmpeg
```

### 本地ASR

```bash
pip install -r requirements-local.txt
brew install whisper-cpp
```

下载 whisper.cpp 模型（示例）：

```bash
mkdir -p ~/.cache/whisper/models
curl -L "https://huggingface.co/ggerganov/whisper.cpp/resolve/main/ggml-large-v3.bin" \
  -o ~/.cache/whisper/models/ggml-large-v3.bin
curl -L "https://huggingface.co/ggerganov/whisper.cpp/resolve/main/ggml-large-v3-turbo.bin" \
  -o ~/.cache/whisper/models/ggml-large-v3-turbo.bin
```

也可通过 `WHISPER_CPP_MODEL` 或 `--whispercpp-model-path` 显式指定模型路径。

## 用法

### 基础（兼容旧用法）

```bash
python summarize_video.py "https://www.bilibili.com/video/BV1pFFCzGE4m/"
```

### 速度与质量平衡（推荐）

```bash
python summarize_video.py "https://www.bilibili.com/video/BV1pFFCzGE4m/" \
  --asr-backend local \
  --local-asr-engine whisper-cpp \
  --asr-model large-v3-turbo \
  --model-missing-policy auto-download \
  --whispercpp-beam-size 2 \
  --whispercpp-best-of 1 \
  --whispercpp-vad true \
  --whispercpp-no-speech-thold 0.55 \
  --whispercpp-suppress-nst true \
  --whispercpp-no-fallback true \
  --speed-target-seconds 300 \
  --speed-cap-policy soft \
  --dedupe-policy medium \
  --whispercpp-no-gpu false \
  --lang zh \
  --allow-danmaku-fallback true \
  --output-dir ~/Downloads/bilibili_summary \
  --debug
```

### 速度回退

```bash
python summarize_video.py "https://www.bilibili.com/video/BV1pFFCzGE4m/" \
  --asr-backend local \
  --local-asr-engine whisper-cpp \
  --asr-model large-v3-turbo
```

## 参数说明

- `--asr-backend local|off`（默认 `local`）
- `--asr-model tiny|base|small|large-v3|large-v3-turbo`（默认 `base`）
- `--local-asr-engine auto|faster-whisper|whisper-cpp`（默认 `auto`）
- `--whispercpp-model-path <path>`（默认自动探测）
- `--whispercpp-beam-size <int>`（默认 `3`）
- `--whispercpp-best-of <int>`（默认 `1`）
- `--whispercpp-vad true|false`（默认 `true`）
- `--whispercpp-no-speech-thold <float>`（默认 `0.40`，范围 `0.0-1.0`）
- `--whispercpp-suppress-nst true|false`（默认 `true`）
- `--whispercpp-no-fallback true|false`（默认 `true`）
- `--whispercpp-no-gpu true|false`（默认 `false`）
- `--model-missing-policy auto-download|error|fallback-base|fallback-danmaku`（默认 `auto-download`）
- `--model-download-timeout <int>`（默认 `1800` 秒）
- `--model-download-retries <int>`（默认 `2`）
- `--model-cache-dir <path>`（默认 `~/.cache/whisper/models`）
- `--model-download-base-url <url>`（默认 HuggingFace whisper.cpp 源）
- `--speed-target-seconds <int>`（默认 `300`）
- `--speed-cap-policy hard|soft|advisory`（默认 `soft`）
- `--dedupe-policy off|medium|strong`（默认 `medium`）
- `--lang zh`（默认 `zh`）
- `--allow-danmaku-fallback true|false`（默认 `true`）
- `--output-dir <path>`（默认 `~/Downloads/bilibili_summary`）
- `--debug`（打印调试日志）

当显式传入 `--asr-model large-v3-turbo` 且未显式设置对应参数时，会自动采用：
`beam_size=2`、`best_of=1`、`no_speech_thold=0.55`、`suppress_nst=true`、`no_fallback=true`、`vad=true`。

## 输出文件

以视频标题为基名（清理非法字符）输出：

- `总结视频-<title>.md`
- `<title>.metadata.json`
- `<title>.transcript.txt`
- `<title>.diagnostics.json`

`diagnostics.json` 关键字段：

- `subtitle_source`: `ai_subtitle|local_asr|danmaku_only|none`
- `asr_model_resolved`
- `asr_backend_detail`
- `decode_params`（beam/best_of/no_gpu/vad/no_speech_thold/suppress_nst/no_fallback）
- `whispercpp_model_path`
- `model_missing_policy`
- `model_auto_downloaded`
- `model_download_url`
- `model_download_bytes`
- `model_download_seconds`
- `fatal_error`
- `asr_elapsed_seconds`
- `speed_target_seconds`
- `speed_cap_policy`
- `speed_target_met`
- `repetition_metrics`
- `dedupe_policy`
- `dedupe_actions`
- `quality_flags`
- `used_cookie`
- `errors`
- `confidence`

## Core ML/ANE（可选二阶段）

当前 Homebrew 版 `whisper-cpp` 通常默认是 Metal 路径。若你需要进一步提速/省电，可在二阶段单独编译启用 Core ML（`WHISPER_COREML=1`）并生成 `ggml-<model>-encoder.mlmodelc` 后再切换二进制。

## 常见错误码

- `E_NO_AI_SUBTITLE`: 无AI字幕，已自动走回退路径
- `E_COOKIE_EXPIRED`: Cookie过期（仅在需要时提示）
- `E_LOCAL_ASR_MISSING`: 本地ASR依赖或模型缺失
- `E_WHISPERCPP_MODEL_MISSING`: 指定 whisper.cpp 模型缺失
- `E_MODEL_DOWNLOAD_FAILED`: 自动下载模型失败
- `E_MODEL_CHECKSUM_MISMATCH`: 下载模型校验失败
- `E_AUDIO_DOWNLOAD_FAILED`: 音频下载失败
- `E_METADATA_API_FAILED`: 官方API失败，已回退 yt-dlp 元信息

## 说明

- 当出现 `E_WHISPERCPP_MODEL_MISSING` / `E_MODEL_DOWNLOAD_FAILED` / `E_MODEL_CHECKSUM_MISMATCH` 且被判定为致命错误时，流程会终止并禁止弹幕回退。
- 弹幕回退仅用于“观众反应摘要”，不等于剧情全文转录。
- 仅用于学习研究，遵守平台条款与版权要求。
