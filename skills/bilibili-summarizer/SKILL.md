---
name: bilibili-summarizer
description: 自动总结B站视频内容，支持无AI字幕回退（本地离线ASR与弹幕摘要），输出总结、元数据、转录与诊断文件。
allowed-tools: Shell,ReadFile,WriteFile
---

# B站视频总结器

面向“有AI字幕”和“无AI字幕”两类视频的统一总结流程。

## 适用场景

- 快速理解长视频要点
- 无AI字幕视频的内容提炼
- 保留可追溯中间产物（metadata/transcript/diagnostics）

## 执行原则（固定顺序）

1. 解析输入（URL/BV/b23短链）得到 `bvid`
2. 拉取官方元信息（主路径）
   - `x/web-interface/view?bvid=...`
   - `x/player/pagelist?bvid=...`
   - `x/player/v2?bvid=...&cid=...`
   - `x/tag/archive/tags?bvid=...`
3. 探测 AI 字幕（`yt-dlp --list-subs` / `yt-dlp -J`）
4. 若存在 `ai-zh`：下载并解析 SRT
5. 若无AI字幕：走本地离线ASR
   - 下载音频（优先 `30216`）
   - `ffmpeg` 转 `16k mono wav`
   - 本地转录优先级由 `--local-asr-engine` 决定：
     - `auto`：`large-v3/large-v3-turbo` 优先 `whisper-cpp`
     - `faster-whisper`：仅跑 faster-whisper
     - `whisper-cpp`：仅跑 whisper-cpp
   - 对 `large-v3/large-v3-turbo` 缺模型时：
     - 默认 `--model-missing-policy auto-download` 自动下载后重试
     - 下载失败/校验失败记为致命错误并终止流程
6. 若本地ASR不可用且允许弹幕回退：拉取弹幕XML并生成“观众反应摘要”
7. 输出 `md + metadata + transcript + diagnostics`

## 关键约束

- Cookie 不是唯一前置条件，仅在受限能力（如特定字幕/会员格式）时使用。
- 弹幕模式只做“反应摘要”，不得伪装成剧情全文。
- 若官方API失败，回退到 `yt-dlp -J` 补齐基础元信息。

## CLI 参数

- `--asr-backend local|off`（默认 `local`）
- `--asr-model tiny|base|small|large-v3|large-v3-turbo`（默认 `base`）
- `--local-asr-engine auto|faster-whisper|whisper-cpp`（默认 `auto`）
- `--whispercpp-model-path <path>`（可选，优先于自动探测）
- `--whispercpp-beam-size <int>`（默认 `3`）
- `--whispercpp-best-of <int>`（默认 `1`）
- `--whispercpp-vad true|false`（默认 `true`）
- `--whispercpp-no-speech-thold <float>`（默认 `0.40`，范围 `0.0-1.0`）
- `--whispercpp-suppress-nst true|false`（默认 `true`）
- `--whispercpp-no-fallback true|false`（默认 `true`）
- `--whispercpp-no-gpu true|false`（默认 `false`）
- `--model-missing-policy auto-download|error|fallback-base|fallback-danmaku`（默认 `auto-download`）
- `--model-download-timeout <int>`（默认 `1800`）
- `--model-download-retries <int>`（默认 `2`）
- `--model-cache-dir <path>`（默认 `~/.cache/whisper/models`）
- `--model-download-base-url <url>`（默认 HuggingFace whisper.cpp 源）
- `--speed-target-seconds <int>`（默认 `300`）
- `--speed-cap-policy hard|soft|advisory`（默认 `soft`）
- `--dedupe-policy off|medium|strong`（默认 `medium`）
- `--lang zh`（默认 `zh`）
- `--allow-danmaku-fallback true|false`（默认 `true`）
- `--output-dir <path>`（默认 `~/Downloads/bilibili_summary`）
- `--debug`（默认 `false`）

当显式传入 `--asr-model large-v3-turbo` 且未显式设置对应参数时，会自动采用：
`beam_size=2`、`best_of=1`、`no_speech_thold=0.55`、`suppress_nst=true`、`no_fallback=true`、`vad=true`。

## 输出规范

- `总结视频-<title>.md`：最终报告
- `<title>.metadata.json`：官方元信息与章节
- `<title>.transcript.txt`：字幕/ASR/弹幕抽样文本
- `<title>.diagnostics.json`：来源与错误码

`diagnostics.json` 包含：

- `subtitle_source`: `ai_subtitle|local_asr|danmaku_only|none`
- `used_cookie`: `true|false`
- `errors`: 错误码数组
- `confidence`: `high|medium|low`
- `asr_model_resolved`: 实际解析后的模型名
- `asr_backend_detail`: 实际命中的本地ASR后端
- `decode_params`: 本地解码参数（beam/best_of/no_gpu）
  （包含 whisper.cpp 的 `vad/no_speech_thold/suppress_nst/no_fallback`）
- `whispercpp_model_path`: 实际使用的 whisper.cpp 模型路径
- `model_missing_policy`: 缺模型策略
- `model_auto_downloaded`: 是否自动下载模型
- `model_download_url`: 自动下载地址
- `model_download_bytes`: 下载体积（字节）
- `model_download_seconds`: 下载耗时（秒）
- `fatal_error`: 致命错误码（存在时流程会终止）
- `asr_elapsed_seconds`: ASR耗时（秒）
- `speed_target_seconds`: 速度目标（秒）
- `speed_cap_policy`: 速度策略
- `speed_target_met`: 是否达成速度目标
- `repetition_metrics`: 重复度统计
- `dedupe_policy`: 去重策略
- `dedupe_actions`: 去重动作计数
- `quality_flags`: 质量告警标签

## 标准命令

```bash
python summarize_video.py "https://www.bilibili.com/video/BV1pFFCzGE4m/"
```

## M 系芯片推荐（5 分钟目标优先）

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
  --allow-danmaku-fallback true
```

## 本地ASR依赖

```bash
pip install -r requirements-local.txt
```

可选：

```bash
brew install whisper-cpp
# 并配置模型文件路径（任选其一）
export WHISPER_CPP_MODEL=/path/to/ggml-large-v3.bin
# 或
python summarize_video.py "<url>" --whispercpp-model-path /path/to/ggml-large-v3.bin
```

## 错误码约定

- `E_NO_AI_SUBTITLE`
- `E_COOKIE_EXPIRED`
- `E_LOCAL_ASR_MISSING`
- `E_WHISPERCPP_MODEL_MISSING`
- `E_MODEL_DOWNLOAD_FAILED`
- `E_MODEL_CHECKSUM_MISMATCH`
- `E_AUDIO_DOWNLOAD_FAILED`
- `E_METADATA_API_FAILED`

## 硬失败规则

- 出现 `E_WHISPERCPP_MODEL_MISSING` / `E_MODEL_DOWNLOAD_FAILED` / `E_MODEL_CHECKSUM_MISMATCH` 且被标记为 `fatal_error` 时，流程会直接终止且不进入弹幕回退。

## 结果解释

- `high`：AI字幕
- `medium`：本地ASR
- `low`：仅弹幕或无文本来源

生成总结时必须在正文中给出来源与置信度说明，避免误导。
