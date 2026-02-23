# Windows环境围棋Web App部署问题快速排查脚本

## 🚨 问题描述
在Windows环境下，围棋Web App虽然显示运行，但任何浏览器访问都显示"网页不存在"

## 🔧 快速排查步骤

### 第一步：检查基础环境
```powershell
# 1. 检查Node.js版本
Write-Host "检查Node.js版本..." -ForegroundColor Green
node --version
npm --version

# 2. 检查端口占用
Write-Host "检查3000端口占用情况..." -ForegroundColor Green
netstat -ano | findstr :3000

# 3. 检查防火墙状态
Write-Host "检查防火墙状态..." -ForegroundColor Green
netsh advfirewall show allprofiles
```

### 第二步：启动问题诊断
```powershell
# 1. 进入项目目录
Write-Host "进入项目目录..." -ForegroundColor Green
cd "C:\path\to\go-weiqi-web-app"

# 2. 清理并重新安装依赖
Write-Host "清理依赖..." -ForegroundColor Green
Remove-Item -Recurse -Force node_modules 2>$null
Remove-Item -Force package-lock.json 2>$null

# 3. 重新安装依赖
Write-Host "重新安装依赖..." -ForegroundColor Green
npm install

# 4. 使用Windows专用脚本启动
Write-Host "使用Windows专用脚本启动..." -ForegroundColor Green
npm run dev:win
```

### 第三步：网络配置检查
```powershell
# 1. 设置环境变量
Write-Host "设置环境变量..." -ForegroundColor Green
$env:NODE_ENV="development"
$env:HOST="0.0.0.0"
$env:PORT="3000"

# 2. 手动启动Vite开发服务器
Write-Host "手动启动Vite开发服务器..." -ForegroundColor Green
node_modules\.bin\vite.cmd --host 0.0.0.0 --port 3000

# 3. 测试本地访问
Write-Host "测试本地访问..." -ForegroundColor Green
try {
    $response = Invoke-WebRequest -Uri "http://localhost:3000" -TimeoutSec 5
    Write-Host "本地访问成功！" -ForegroundColor Green
} catch {
    Write-Host "本地访问失败：$($_.Exception.Message)" -ForegroundColor Red
}
```

### 第四步：防火墙配置
```powershell
# 1. 添加Node.js到防火墙例外（管理员权限）
Write-Host "配置防火墙例外（需要管理员权限）..." -ForegroundColor Yellow

# 2. 查找Node.js安装路径
$nodePath = Get-Command node.exe | Select-Object -ExpandProperty Source
Write-Host "Node.js路径: $nodePath" -ForegroundColor Green

# 3. 添加防火墙规则（需要管理员权限）
Write-Host "请在PowerShell中以管理员身份运行以下命令：" -ForegroundColor Yellow
Write-Host "netsh advfirewall firewall add rule name="Node.js Development" dir=in action=allow program="$nodePath" enable=yes" -ForegroundColor Cyan

# 4. 或者临时关闭测试
Write-Host "或临时关闭防火墙进行测试（不推荐）：" -ForegroundColor Yellow
Write-Host "netsh advfirewall set allprofiles state off" -ForegroundColor Cyan
```

### 第五步：完整解决方案
```powershell
# 完整的Windows部署解决方案脚本
Write-Host "执行完整解决方案..." -ForegroundColor Green

# 1. 环境清理
Write-Host "1. 环境清理..." -ForegroundColor Green
Get-Process | Where-Object {$_.Name -like "*node*"} | Stop-Process -Force 2>$null
Remove-Item -Recurse -Force node_modules 2>$null
Remove-Item -Force package-lock.json 2>$null

# 2. 重新安装
Write-Host "2. 重新安装依赖..." -ForegroundColor Green
npm install

# 3. 启动应用
Write-Host "3. 启动应用..." -ForegroundColor Green
npm run dev:win

# 4. 等待用户确认
Read-Host "请确认应用是否正常启动后按Enter继续..."
```

## 🎯 常见问题解决方案

### 问题1：端口被占用
```powershell
# 解决方案：更换端口或结束占用进程
# 1. 查找占用进程的PID
netstat -ano | findstr :3000

# 2. 结束占用进程（假设PID为12345）
taskkill /F /PID 12345

# 3. 或者修改package.json中的端口
# 在vite.config.ts中修改port为3001
```

### 问题2：防火墙阻止
```powershell
# 解决方案：添加防火墙例外
# 1. 查找Node.js路径
where node

# 2. 添加防火墙规则（管理员权限）
netsh advfirewall firewall add rule name="Go-Weiqi Web App" dir=in action=allow program="C:\Program Files\nodejs\node.exe" enable=yes

# 3. 验证规则
netsh advfirewall firewall show rule name="Go-Weiqi Web App"
```

### 问题3：网络绑定问题
```powershell
# 解决方案：手动指定网络配置
# 1. 设置环境变量
$env:HOST="0.0.0.0"
$env:PORT="3000"

# 2. 使用特定命令启动
set HOST=0.0.0.0 && set PORT=3000 && npm run dev:win

# 3. 或者修改vite.config.ts
# server: { host: '0.0.0.0', port: 3000 }
```

### 问题4：依赖版本问题
```powershell
# 解决方案：清理并重新安装
# 1. 完全清理
Remove-Item -Recurse -Force node_modules 2>$null
Remove-Item -Force package-lock.json 2>$null
Remove-Item -Force .npmrc 2>$null

# 2. 清理npm缓存
npm cache clean --force

# 3. 重新安装
npm install

# 4. 如果还有问题，使用yarn
npm install -g yarn
yarn install
```

## 📞 验证步骤

### 成功启动的标志
1. 控制台显示：`Local: http://localhost:3000/`
2. 控制台显示：`Local: http://192.168.x.x:3000/`
3. 浏览器访问正常显示围棋界面

### 验证命令
```powershell
# 测试本地访问
try {
    $response = Invoke-WebRequest -Uri "http://localhost:3000" -TimeoutSec 10
    if ($response.StatusCode -eq 200) {
        Write-Host "✅ 本地访问成功！" -ForegroundColor Green
    }
} catch {
    Write-Host "❌ 本地访问失败" -ForegroundColor Red
}

# 测试网络访问
$localIP = Get-NetIPAddress -AddressFamily IPv4 -InterfaceAlias "以太网" | Select-Object -ExpandProperty IPAddress
try {
    $response = Invoke-WebRequest -Uri "http://$localIP:3000" -TimeoutSec 10
    if ($response.StatusCode -eq 200) {
        Write-Host "✅ 网络访问成功！IP: $localIP" -ForegroundColor Green
    }
} catch {
    Write-Host "❌ 网络访问失败" -ForegroundColor Red
}
```

## 🚨 紧急情况处理

### 如果所有方法都失败：
1. **完全重新安装**：
   ```powershell
   # 删除整个node_modules和package-lock.json
   # 重新执行 npm install
   ```

2. **使用Docker**（备用方案）：
   ```powershell
   # 创建Dockerfile
   # 使用预构建的镜像
   ```

3. **联系技术支持**：
   - 提供本脚本的执行结果
   - 提供具体的错误信息
   - 提供系统环境信息

---

**脚本创建时间**: 2026年2月23日 05:18  
**适用版本**: 围棋Web App v1.0.0  
**测试环境**: Windows 11 + Node.js 20.x  
**支持语言**: PowerShell  

🔧 **使用说明**: 将此脚本保存为 `.ps1` 文件，在PowerShell中执行，按照提示逐步排查和解决问题。