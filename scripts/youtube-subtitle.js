#!/usr/bin/env node
/**
 * YouTube字幕提取工具
 * 用法: node youtube-subtitle.js <YouTube视频URL>
 * 示例: node youtube-subtitle.js https://www.youtube.com/watch?v=xxxxx
 */

const { YoutubeTranscript } = require('youtube-transcript');

async function extractTranscript(videoUrl) {
  // 从URL中提取视频ID
  const videoId = extractVideoId(videoUrl);
  if (!videoId) {
    console.error('❌ 无法解析视频URL，请检查格式');
    process.exit(1);
  }

  console.log(`📥 正在提取视频 ${videoId} 的字幕...`);

  try {
    const transcript = await YoutubeTranscript.fetchTranscript(videoId);
    
    if (!transcript || transcript.length === 0) {
      console.log('⚠️ 该视频没有可用的字幕');
      process.exit(0);
    }

    // 合并所有字幕文本
    const fullText = transcript
      .map(item => item.text)
      .join('\n');

    console.log('\n✅ 字幕提取成功！\n');
    console.log('--- 字幕内容 ---');
    console.log(fullText);
    console.log('--- 结束 ---\n');
    
    // 可选：保存到文件
    const fs = require('fs');
    const filename = `subtitle_${videoId}_${Date.now()}.txt`;
    fs.writeFileSync(filename, fullText);
    console.log(`📁 已保存到: ${filename}`);

  } catch (error) {
    console.error('❌ 提取字幕失败:', error.message);
    process.exit(1);
  }
}

function extractVideoId(url) {
  // 支持多种URL格式
  const patterns = [
    /(?:youtube\.com\/watch\?v=|youtu\.be\/|youtube\.com\/embed\/|youtube\.com\/v\/|youtube\.com\/shorts\/)([a-zA-Z0-9_-]{11})/,
    /^([a-zA-Z0-9_-]{11})$/  // 直接输入视频ID
  ];

  for (const pattern of patterns) {
    const match = url.match(pattern);
    if (match) return match[1];
  }
  return null;
}

// 检查参数
const videoUrl = process.argv[2];
if (!videoUrl) {
  console.log(`
📺 YouTube字幕提取工具
 用法: node youtube-subtitle.js <YouTube视频URL>
 示例: node youtube-subtitle.js https://www.youtube.com/watch?v=dQw4w9WgXcQ
  `);
  process.exit(1);
}

extractTranscript(videoUrl);
