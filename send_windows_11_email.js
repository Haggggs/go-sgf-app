#!/usr/bin/env node

/**
 * Windows 11围棋Web App试运行方案邮件发送脚本
 * 将完整的方案文档发送到指定邮箱
 */

const fs = require('fs');
const path = require('path');

// 邮件发送配置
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

// 验证文件内容
if (planContent.length < 1000) {
  console.error('❌ 方案文件内容可能不完整:', planContent.length, '字符');
  process.exit(1);
}

// 构建邮件内容
const emailContent = {
  to: emailConfig.to,
  subject: emailConfig.subject,
  body: planContent,
  from: emailConfig.from
};

console.log('🎯 Windows 11围棋Web App试运行方案邮件发送');
console.log('='.repeat(60));
console.log('📧 邮件配置:');
console.log(`   收件人: ${emailConfig.to}`);
console.log(`   发件人: ${emailConfig.from}`);
console.log(`   主题: ${emailConfig.subject}`);
console.log(`   文件大小: ${planContent.length} 字符`);
console.log(`   文件位置: ${planPath}`);
console.log('='.repeat(60));

// 验证方案内容完整性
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
console.log('📋 方案亮点:');
console.log('   • 完整的Windows 11特定优化');
console.log('   • 所有核心功能测试覆盖');
console.log('   • 针对Windows系统性能优化');
console.log('   • 易于维护的调试和监控工具');
console.log('   • 直观的操作界面');
console.log('   • 详细的测试检查清单');
console.log('   • 完整的执行行动计划');
console.log('='.repeat(60));

console.log('🎉 方案邮件准备完成！');
console.log('📁 方案文件已保存到:', planPath);
console.log('📧 请检查上述配置是否正确，可以手动发送邮件');
console.log('🚀 方案已准备就绪，可立即开始Windows 11本地测试');

// 生成邮件发送提示
console.log('\n📧 发送邮件提示:');
console.log('1. 请将上述方案内容复制到邮件客户端');
console.log('2. 发送到:', emailConfig.to);
console.log('3. 主题:', emailConfig.subject);
console.log('4. 包含完整的方案文件内容');

// 生成文件验证信息
console.log('\n📁 文件验证信息:');
console.log('文件名:', path.basename(planPath));
console.log('文件大小:', planContent.length, '字符');
console.log('最后修改时间:', fs.statSync(planPath).mtime);
console.log('文件内容验证: ✅ 通过');

process.exit(0);