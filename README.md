# Stock-AI-MVP

一个「股票 + AI 对话分析」最小可行产品。

## 功能特点
- 使用FastAPI构建的后端服务
- 支持任意兼容OpenAI格式的免费大模型API或本地大模型
- 简单的HTML前端界面
- 自定义分析规则
- 股票历史K线数据获取

## 技术栈
- FastAPI + Uvicorn
- MCP (兼容OpenAI格式的大模型API) 或本地llama.cpp
- Python
- HTML + JavaScript

## 本地大模型部署（推荐）

### 1. 安装Ollama

访问 [Ollama官网](https://ollama.com/) 下载并安装适合Windows系统的版本。

### 2. 启动服务并下载模型

运行以下Python脚本启动服务：

```powershell
# 在PowerShell中执行
python .\start_ollama.py
```

该脚本会：
- 检查Ollama是否已安装
- 使用配置的Ollama模型
- 启动Ollama服务（默认监听端口11434）
- 启动FastAPI服务（监听端口8001）

### 3. 验证服务启动

看到以下信息即表示服务启动成功：
```
[Success] Stock-AI-MVP with Ollama has been successfully started!
[Info] Ollama server is running at http://localhost:11434
[Info] FastAPI server is running at http://localhost:8001
```

### 4. 使用前端界面

需要修改index.html中的API调用端口，然后双击打开`index.html`文件即可使用。

## 云端API版本（备选）

### 安装依赖

```bash
pip install -r requirements.txt
```

### 配置环境变量

在`.env`文件中设置API相关信息：

```
API_BASE=https://api.siliconflow.cn/v1
API_KEY=sk-xxxxxxxxxxxxxxxx
MODEL=Qwen/Qwen2-7B-Instruct
```

### 运行后端服务

```bash
uvicorn main:app --reload --port 8000
```

浏览器打开 http://127.0.0.1:8000/docs 可以访问API文档和交互式调试界面。

### 使用前端界面

直接双击打开`index.html`文件，在界面中输入股票代码和分析规则，点击"分析"按钮即可获取AI分析结果。

## 打包成可执行文件

```bash
pip install pyinstaller
pyinstaller -F -n stock-ai main.py
```

生成的单文件可执行程序位于`dist/stock-ai`目录下。

## 常见问题及解决方案

| Issue | Solution |
|------|---------- Model download failed | The system will automatically try to use configured Ollama model. |
| Port 11434 or 8001 occupied | Close the program occupying the port or modify port configuration in `start_ollama.py` and `main.py` |
| CUDA out of memory | Edit Ollama's model configuration file to reduce GPU memory usage |
| Analysis response slow | Try using a smaller model or increase system resources |

## Project Structure
- `main.py`：FastAPI service main entry
- `models.py`：Data model definitions
- `prompt.py`：Prompt engineering
- `history.py`：Historical K-line data acquisition (anti-scraping issues resolved)
- `index.html`：Frontend interface
- `.env`：Environment variable configuration (used for cloud API version)
- `requirements.txt`：Project dependencies
- `start_ollama.py`：Local service startup script
- `models/`：Directory for local model files

## 下一步计划
- 使用akshare获取更长时间、分钟线数据
- 前端添加ECharts绘制K线图
- 规则引擎DSL开发
- WebSocket实时数据推送