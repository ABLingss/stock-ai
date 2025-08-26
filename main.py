import os, httpx, json
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from models import AnalyzeRequest
from prompt import build_prompt
from dotenv import load_dotenv
from history import fetch_sina_daily
import httpx
import os
import logging

# 配置日志
logging.basicConfig(
    level=logging.DEBUG,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    datefmt='%Y-%m-%d %H:%M:%S'
)
logger = logging.getLogger("stock-ai-mvp")


load_dotenv()
app = FastAPI(title="Stock-AI-MVP")
app.add_middleware(CORSMiddleware, allow_origins=["*"], allow_methods=["*"], allow_headers=["*"])


# 从云端API改为本地模型
# API_BASE = os.getenv("API_BASE")
# API_KEY  = os.getenv("API_KEY")
# MODEL    = os.getenv("MODEL")

# Ollama模型配置
API_BASE = "http://localhost:11434/api"
# Ollama不需要API密钥
MODEL = "modelscope2ollama-registry.azurewebsites.net/qwen/Qwen2.5-7B-Instruct-gguf:Q4_K_M"  # Ollama模型名称


@app.post("/analyze")
async def analyze(req: AnalyzeRequest):
    logger.debug(f"Received analyze request for symbol: {req.symbol}")
    logger.debug(f"Number of candles: {len(req.candles)}, Number of rules: {len(req.rules)}")
    
    prompt = build_prompt([c.dict() for c in req.candles], req.rules)
    logger.debug(f"Built prompt for Ollama API call")
    
    headers = {"Content-Type": "application/json"}
    payload = {
        "model": MODEL,
        "prompt": prompt,
        "stream": False
    }
    
    logger.debug(f"Calling Ollama API at {API_BASE}/generate with model: {MODEL}")
    try:
        async with httpx.AsyncClient() as cli:
            r = await cli.post(f"{API_BASE}/generate", headers=headers, json=payload, timeout=60)  # 增加超时时间
        
        logger.debug(f"Ollama API response status: {r.status_code}")
        if r.status_code != 200:
            logger.error(f"Ollama API returned error: {r.status_code}, {r.text}")
            raise HTTPException(r.status_code, r.text)
        
        result = r.json()
        logger.debug("Successfully received response from Ollama API")
        return {"answer": result["response"]}
    except Exception as e:
        logger.error(f"Error in analyze endpoint: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))


@app.get("/history/{symbol}")
def get_history(symbol: str):
    """获取股票的历史K线数据"""
    logger.debug(f"Received history request for symbol: {symbol}")
    try:
        data = fetch_sina_daily(symbol)
        print(data)
        logger.debug(f"Successfully fetched history data for symbol: {symbol}, data points: {len(data) if data else 0}")
        return {"symbol": symbol, "data": data}
    except Exception as e:
        logger.error(f"Failed to fetch history data for symbol {symbol}: {str(e)}")
        raise HTTPException(status_code=500, detail=f"获取历史数据失败: {str(e)}")


# 健康检查
@app.get("/")
def root():
    logger.debug("Health check endpoint called")
    return {"status": "ok"}