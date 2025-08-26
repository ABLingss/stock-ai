# 弃用 llama-cpp-python 的可行性分析

## 1. 当前项目架构与 llama-cpp-python 的作用

通过代码分析，llama-cpp-python 在当前项目中的主要作用是：
- 在 `run_local.ps1` 脚本中被动态安装
- 用于启动本地 LLM 服务（监听端口 8000）
- `main.py` 通过 HTTP 请求与本地 LLM 服务交互
- 服务调用格式遵循 OpenAI API 规范

## 2. 弃用可行性评估

**结论：完全可行**，但需要替换为其他 LLM 服务方案。以下是几种替代方案：

### 方案 1：使用云 API 服务
- **优点**：无需本地安装依赖，配置简单
- **缺点**：需要网络连接，可能产生费用
- **实现方式**：修改 `main.py` 中的 API_BASE、API_KEY 和 MODEL 配置

### 方案 2：使用 Ollama 本地服务
- **优点**：安装简单，支持多种模型
- **缺点**：需要额外安装 Ollama 软件
- **实现方式**：安装 Ollama 后，修改 API_BASE 为 Ollama 服务地址

### 方案 3：使用其他 Python 库（如 ctransformers）
- **优点**：保持 Python 生态，无需额外软件
- **缺点**：可能仍需要编译依赖
- **实现方式**：替换 `run_local.ps1` 中的模型加载代码

## 3. 推荐实施方案（方案 2：使用 Ollama）

### 步骤 1：安装 Ollama
- 访问 [Ollama 官网](https://ollama.com/) 下载并安装
- 安装后在命令行运行 `ollama pull qwen2.5:7b-instruct-q4_K_M` 下载模型

### 步骤 2：修改项目配置
- 修改 `main.py` 中的配置：
  ```python
  API_BASE = "http://localhost:11434/v1"
  API_KEY = "dummy"
  MODEL = "qwen2.5:7b-instruct-q4_K_M"
  ```

### 步骤 3：更新启动脚本
- 创建新的 `start_ollama.ps1` 脚本，内容如下：
  ```powershell
  # 确保中文显示正常
  $OutputEncoding = [System.Text.UTF8Encoding]::new()
  [Console]::OutputEncoding = [System.Text.UTF8Encoding]::new()

  Write-Host "[Info] Starting Ollama service..."
  # 检查 Ollama 是否已安装
  try {
      Get-Command ollama -ErrorAction Stop | Out-Null
  } catch {
      Write-Host "[Error] Ollama not found! Please install Ollama first."
      exit 1
  }

  # 启动 Ollama 服务（如果尚未启动）
  Start-Process -FilePath "ollama" -ArgumentList "serve" -PassThru

  # 等待服务启动
  Start-Sleep -Seconds 5

  # 启动 FastAPI 服务
  Write-Host "[Info] Starting FastAPI server..."
  $fastApiProcess = Start-Process -FilePath "powershell.exe" -ArgumentList "-Command uvicorn main:app --reload --port 8001" -PassThru

  # 等待 FastAPI 启动
  Start-Sleep -Seconds 5

  Write-Host ""
  Write-Host "Stock-AI-MVP Started Successfully!"
  Write-Host ""
  Write-Host "[Success] Stock-AI-MVP with Ollama has been successfully started!"
  Write-Host "[Info] Ollama server is running at http://localhost:11434"
  Write-Host "[Info] FastAPI server is running at http://localhost:8001"
  Write-Host "[Info] Please double-click to open index.html to start using."
  Write-Host "[Info] Press any key to close all services and exit..."

  # 等待用户按键
  $null = $Host.UI.RawUI.ReadKey("NoEcho,IncludeKeyDown")

  # 关闭服务
  Write-Host "[Info] Closing all services..."
  $fastApiProcess | Stop-Process -Force -ErrorAction SilentlyContinue
  Get-Process -Name "ollama*" | Stop-Process -Force -ErrorAction SilentlyContinue
  Write-Host "[Info] All services have been closed. Thank you for using!"
  ```

### 步骤 4：更新文档
- 更新 `README.md` 和 `quick_start.md` 中的模型安装和启动说明

## 4. 总结

弃用 llama-cpp-python 是可行的，推荐使用 Ollama 作为替代方案，它提供了更简单的安装体验和良好的模型支持。按照上述步骤实施，可以解决当前遇到的依赖问题，同时保持项目的核心功能不变。