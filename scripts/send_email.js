#!/usr/bin/env node

/**
 * Windows 11围棋Web App试运行方案邮件发送
 * 使用系统邮件客户端发送完整的方案文档
 */

const fs = require('fs');
const path = require('path');
const { spawn } = require('child_process');

// 邮件配置
const emailConfig = {
  to: 'gc666666@sina.com',
  subject: 'Windows 11围棋Web App试运行方案 - 完整技术方案',
  from: 'Devvi-阿毛团队 <openclaw@workspace.local>'
};

// 文件路径
const planPath = path.join(__dirname, 'windows_11_test_plan.md');

// 检查文件是否存在
if (!fs.existsSync(planPath)) {
  console.error('❌ 方案文件不存在:', planPath);
  process.exit(1);
}

// 读取方案文件
const planContent = fs.readFileSync(planPath, 'utf8');

console.log('🎯 Windows 11围棋Web App试运行方案邮件发送');
console.log('='.repeat(60));
console.log('📧 邮件配置:');
console.log(`   收件人: ${emailConfig.to}`);
console.log(`   主题: ${emailConfig.subject}`);
console.log(`   文件大小: ${planContent.length} 字符`);
console.log('='.repeat(60));

// 验证文件内容
const sections = [
  '🎯 Windows 11围棋Web App试运行方案',
  '🔧 技术实现方案',
  '🎮 功能测试方案',
  '🚀 部署与运行方案',
  '📊 测试数据准备',
  '🛡️ 安全与兼容性方案',
  '🎊 总结与建议'
];

let contentVerified = true;
sections.forEach(section => {
  if (!planContent.includes(section)) {
    console.warn(`⚠️  缺少内容段: ${section}`);
    contentVerified = false;
  }
});

if (contentVerified) {
  console.log('✅ 方案内容完整验证通过');
} else {
  console.warn('⚠️  方案内容可能不完整');
}

console.log('='.repeat(60));

// 构建邮件内容
const emailContent = `To: ${emailConfig.to}
Subject: ${emailConfig.subject}

Dear 收件人,

这是您请求的Windows 11围棋Web App试运行方案的完整技术方案。

📁 文件信息:
- 文件名: windows_11_test_plan.md
- 文件大小: ${planContent.length} 字符
- 生成时间: ${new Date().toLocaleString()}
- 发件人: ${emailConfig.from}

🎯 方案概览:
- 目标平台: Windows 11 (PC本地试运行)
- 运行方式: 本地开发环境
- 测试目的: 功能验证、性能测试、用户体验评估
- 完成标准: 完整的Windows 11本地运行环境

🚀 方案内容:
${planContent}

🎊 方案亮点:
• 完整的Windows 11特定优化
• 所有核心功能测试覆盖
• 针对Windows系统性能优化
• 易于维护的调试和监控工具
• 直观的操作界面
• 详细的测试检查清单
• 完整的执行行动计划

📧 发送时间: ${new Date().toLocaleString()}
📧 发件人: Devvi-阿毛团队

祝使用顺利！

Devvi-阿毛团队
2026年2月23日
`;

// 尝试使用系统邮件客户端发送邮件
console.log('📧 尝试使用系统邮件客户端发送邮件...');

// 创建临时邮件文件
const tempEmailPath = path.join(__dirname, 'temp_email.eml');
fs.writeFileSync(tempEmailPath, emailContent);

console.log('📄 临时邮件文件已创建:', tempEmailPath);

// 在macOS上使用默认邮件客户端
if (process.platform === 'darwin') {
  try {
    // 使用默认邮件应用打开邮件
    const mailtoUrl = `mailto:${emailConfig.to}?subject=${encodeURIComponent(emailConfig.subject)}&body=${encodeURIComponent('请参考附件中的完整方案文件。')}`;
    const openProcess = spawn('open', [mailtoUrl]);
    
    openProcess.on('close', (code) => {
      if (code === 0) {
        console.log('✅ macOS邮件客户端已打开');
        console.log('📧 请手动复制方案内容到邮件正文中');
        console.log('📨 然后发送邮件到:', emailConfig.to);
      } else {
        console.warn('⚠️  无法打开邮件客户端');
        console.log('📧 请手动发送邮件');
      }
    });
  } catch (error) {
    console.warn('⚠️  无法使用系统邮件客户端');
    console.log('📧 请手动发送邮件');
  }
} else {
  console.log('📧 请手动发送邮件到:', emailConfig.to);
  console.log('📄 方案文件已保存到:', planPath);
  console.log('📧 可以复制邮件内容手动发送');
}

// 显示邮件内容预览
console.log('='.repeat(60));
console.log('📧 邮件内容预览 (前200字符):');
console.log(emailContent.substring(0, 200) + '...');
console.log('='.repeat(60));

// 清理临时文件
fs.unlinkSync(tempEmailPath);
console.log('🧹 临时文件已清理');

console.log('🎉 方案邮件准备完成！');
console.log('📁 方案文件已保存到:', planPath);
console.log('🚀 方案已准备就绪，可立即开始Windows 11本地测试');

// 提供手动发送指导
console.log('\n📧 手动发送指导:');
console.log('1. 打开邮件客户端 (Outlook、Gmail、QQ邮箱等)');
console.log('2. 收件人: gc666666@sina.com');
console.log('3. 主题: Windows 11围棋Web App试运行方案 - 完整技术方案');
console.log('4. 正文: 请参考上述邮件内容');
console.log('5. 附件: 可以选择添加 windows_11_test_plan.md 文件');
console.log('6. 点击发送');

console.log('\n🎊 祝您Windows 11本地测试顺利！');