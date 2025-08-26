from pydantic import BaseModel
from typing import List, Dict
from pydantic import BaseModel


class Candle(BaseModel):
    date: str
    open: float
    high: float
    low: float
    close: float
    volume: int


class AnalyzeRequest(BaseModel):
    symbol: str
    rules: List[str]               # 用户自定义规则
    candles: List[Candle]          # 前端/脚本已经拉好的历史 K 线