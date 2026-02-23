# Windows 11围棋Web App快速部署指南

## 🚀 5分钟快速部署

### 第一步：环境准备（2分钟）
```powershell
# 1. 检查Node.js版本（需要 >= 20.0.0）
node --version

# 2. 如果版本不足，下载LTS版本
# 访问：https://nodejs.org/
```

### 第二步：项目配置（2分钟）
```powershell
# 1. 克隆项目
git clone https://github.com/galthran2027/go-weiqi-web-app.git
cd go-weiqi-web-app

# 2. 安装依赖
npm install
```

### 第三步：启动应用（1分钟）
```powershell
# 使用Windows专用启动命令
npm run dev:win
```

### 第四步：访问应用
- 本地访问：http://localhost:3000
- 网络访问：http://你的IP:3000

## 🔧 如果遇到问题

### 问题：浏览器无法访问
```powershell
# 1. 检查端口占用
netstat -ano | findstr :3000

# 2. 如果端口被占用，结束占用进程
taskkill /F /PID [PID]

# 3. 或者使用备用端口
# 修改vite.config.ts中的port为3001
```

### 问题：防火墙阻止
```powershell
# 以管理员身份运行PowerShell，执行：
netsh advfirewall firewall add rule name="Go-Weiqi Web App" dir=in action=allow program="C:\Program Files\nodejs\node.exe" enable=yes
```

### 问题：依赖版本问题
```powershell
# 1. 完全清理
Remove-Item -Recurse -Force node_modules 2>$null
Remove-Item -Force package-lock.json 2>$null

# 2. 重新安装
npm install
```

## 📋 完整部署脚本

将以下脚本保存为 `deploy.ps1` 并执行：

```powershell
# Windows围棋Web App一键部署脚本
Write-Host "开始围棋Web App Windows部署..." -ForegroundColor Green

# 1. 环境检查
Write-Host "1. 检查环境..." -ForegroundColor Green
node --version
npm --version

# 2. 进入项目目录
Write-Host "2. 进入项目目录..." -ForegroundColor Green
cd "C:\path\to\go-weiqi-web-app"

# 3. 清理和安装
Write-Host "3. 清理并安装依赖..." -ForegroundColor Green
Remove-Item -Recurse -Force node_modules 2>$null
Remove-Item -Force package-lock.json 2>$null
npm install

# 4. 启动应用
Write-Host "4. 启动应用..." -ForegroundColor Green
npm run dev:win

Write-Host "部署完成！请访问 http://localhost:3000" -ForegroundColor Green
```

## 🎯 验证部署成功

### 成功标志
- ✅ 控制台显示：`Local: http://localhost:3000/`
- ✅ 浏览器正常显示围棋界面
- ✅ 可以进行基本操作

### 测试步骤
1. 打开浏览器访问 http://localhost:3000
2. 检查19×19棋盘是否正常显示
3. 尝试点击棋盘交叉点
4. 检查计时器是否正常运行

## 📞 技术支持

### 如果问题依然存在：
1. 运行完整排查脚本：
   ```powershell
   .\windows_deployment_troubleshoot.ps1
   ```

2. 检查详细日志：
   ```powershell
   # 查看npm运行日志
   npm run dev:win
   ```

3. 联系支持并提供：
   - Node.js和npm版本
   - 错误信息截图
   - 执行结果日志

---

**创建时间**: 2026年2月23日  
**部署时间**: 预计5分钟  
**适用版本**: 围棋Web App v1.0.0  
**系统要求**: Windows 11 + Node.js 20.x+  

🚀 **快速部署**: Windows用户现在可以在5分钟内完成围棋Web App的部署和运行！