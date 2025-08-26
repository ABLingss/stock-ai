# Stock-AI-MVP Local LLM Version - Quick Start Guide


**Note:** This guide has been updated to use Python script instead of PowerShell script for better compatibility and stability.

This guide will help you start and use the local LLM version of Stock-AI-MVP system in minutes.

## System Requirements

- **Operating System**: Windows 10/11
- **GPU**: NVIDIA GTX 1080 or higher (8GB VRAM or more)
- **Memory**: At least 16GB RAM
- **Storage**: At least 10GB of free space (for model files)
- **Python**: Python 3.10 or higher recommended

## Quick Start Steps

### 1. Install Ollama

Visit [Ollama official website](https://ollama.com/) to download and install the version suitable for Windows.

### 2. Prepare Model Files (Optional)

If you have downloaded the split GGUF model files separately, place them in the `models` directory with the following names:
- `qwen2.5-7b-instruct-q4_k_m-00001-of-00002.gguf`
- `qwen2.5-7b-instruct-q4_k_m-00002-of-00002.gguf`

The system will automatically detect and use these local files if available.

### 3. Start All Services with One Click

Execute the following command in PowerShell:

```powershell
# Run in the project root directory
python .\start_ollama.py
```

This script will automatically:
- Check if Ollama is installed
- Check for local split GGUF model files and create the model if found
- If no local files, attempt to download the `qwen2.5:7b-instruct-q4_K_M` model (approximately 4.7GB)
- Start Ollama service (occupying port 11434)
- Start FastAPI service (occupying port 8001)
- Display startup status and usage instructions

### 4. Use the Frontend Interface

Double-click to open the `index.html` file in the project directory, then:
1. Enter the stock code in the "Symbol" input box (e.g., `sh600519`)
2. Enter the analysis rule in the "Rule" text box (e.g., `Stock price falls below 5-day moving average`)
3. Click the "Analyze" button
4. Wait for the system to fetch data and perform analysis
  5. View the analysis results provided by AI

## 常见问题及解决方案

### 1. Ollama安装失败

- **问题**: 无法安装Ollama
- **解决方法**: 访问Ollama官网，下载最新版本并尝试重新安装

### 2. Model Download Failed

- **Issue**: Model download fails when running start_ollama.py
- **Solution**: Manually run `ollama pull qwen2.5:7b-instruct-q4_K_M` command to download the model

### 3. Port Occupied

- **Issue**: Port 11434 or 8001 is occupied by another program
- **Solution**: 
  1. Close the program occupying the port
  2. Or modify the relevant port configuration in `start_ollama.py`
  3. Also update `API_BASE` in `main.py` and API call ports in `index.html`

### 4. CUDA Out of Memory Error

- **Issue**: CUDA out of memory error occurs during startup
- **Solution**: Edit Ollama's model configuration file to reduce GPU memory usage

### 5. 分析结果响应慢

- **问题**: 本地大模型推理速度较慢
- **解决方法**: 
  1. 确保GPU加速已启用
  2. 减少请求的token数量（修改`main.py`中的`max_tokens`参数）

## 服务管理

### 查看服务状态

- Ollama服务: http://localhost:11434
- FastAPI服务: http://localhost:8001/docs

### 停止服务

- 按任意键可以关闭`start_ollama.py`脚本启动的所有服务
- 或者直接关闭相关的PowerShell窗口

## 进阶配置

### 修改本地大模型参数

编辑`start_ollama.py`文件可以调整以下参数：
- `--model`: 模型文件路径
- `--n_gpu_layers`: GPU加速层数（根据显卡显存调整）
- `--port`: 服务端口
- `--n_ctx`: 上下文窗口大小

### 修改FastAPI服务参数

在启动命令中添加参数：

```powershell
uvicorn main:app --reload --port 8001 --workers 2
```

## 下一步做什么

- 尝试不同的股票代码和分析规则
- 根据README.md中的下一步计划，自行扩展功能
- 如有任何问题或建议，请联系项目维护者

祝您使用愉快！🚀