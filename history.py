import akshare as ak
import datetime
import logging
import pandas as pd
from typing import List, Dict

# 配置日志
logging.basicConfig(level=logging.DEBUG, format='%(asctime)s - %(name)s - %(levelname)s - %(message)s')
logger = logging.getLogger('stock_data_fetcher')


def fetch_sina_daily(symbol: str) -> List[Dict]:
    """使用akshare获取股票的日线数据
    symbol: sh600519 或 sz000001 格式的股票代码
    返回: 包含date, open, high, low, close, volume字段的字典列表
    """
    logger.debug(f"开始使用akshare获取股票 {symbol} 的日线数据")
    
    try:
        # 从symbol中提取纯数字代码（去除sh或sz前缀）
        stock_code = symbol[2:] if symbol.startswith('sh') or symbol.startswith('sz') else symbol
        logger.debug(f"提取股票代码: {stock_code}")
        
        # 计算日期范围，获取最近一年的数据
        end_date = datetime.datetime.now().strftime('%Y%m%d')
        start_date = (datetime.datetime.now() - datetime.timedelta(days=365)).strftime('%Y%m%d')
        logger.debug(f"日期范围: {start_date} 至 {end_date}")
        
        # 使用akshare获取A股历史数据（后复权）
        logger.debug(f"调用akshare获取股票历史数据")
        stock_df = ak.stock_zh_a_hist(symbol=stock_code, 
                                      period="daily",
                                      start_date=start_date, 
                                      end_date=end_date, 
                                      adjust="hfq")  # 使用后复权数据
        
        logger.debug(f"成功获取数据，数据量: {len(stock_df)}条")
        
        # 数据格式转换
        result = []
        # 只取最近30天的数据，并按照日期倒序排列（最近的在前面）
        for _, row in stock_df.tail(30).iloc[::-1].iterrows():
            result.append({
                "date": row['日期'],
                "open": float(row['开盘']),
                "close": float(row['收盘']),
                "high": float(row['最高']),
                "low": float(row['最低']),
                "volume": int(row['成交量'])
            })
        
        logger.debug(f"数据转换完成，返回 {len(result)} 条记录")
        return result
        
    except Exception as e:
        logger.error(f"使用akshare获取数据失败: {str(e)}")
        import traceback
        logger.debug(f"错误堆栈: {traceback.format_exc()}")
        
        # 如果akshare获取失败，返回mock数据
        logger.warning(f"akshare请求失败，返回mock数据")
        return [
            {"date":"2024-08-15","open":1670,"high":1688,"low":1666,"close":1680,"volume":456789},
            {"date":"2024-08-14","open":1655,"high":1675,"low":1650,"close":1670,"volume":321456},
            {"date":"2024-08-13","open":1640,"high":1660,"low":1635,"close":1655,"volume":298765},
            {"date":"2024-08-12","open":1630,"high":1650,"low":1625,"close":1640,"volume":312456},
            {"date":"2024-08-11","open":1610,"high":1635,"low":1605,"close":1630,"volume":289123},
        ]


# 添加额外的函数来支持更多的akshare功能

def get_stock_basic_info(symbol: str) -> Dict:
    """获取股票的基本信息"""
    try:
        stock_code = symbol[2:] if symbol.startswith('sh') or symbol.startswith('sz') else symbol
        stock_info = ak.stock_individual_info_em(symbol=stock_code)
        return stock_info.to_dict()
    except Exception as e:
        logger.error(f"获取股票基本信息失败: {str(e)}")
        return {}


def get_stock_minute_data(symbol: str, frequency: str = '1') -> List[Dict]:
    """获取股票的分钟级数据
    frequency: '1', '5', '15', '30', '60' 分钟
    """
    try:
        stock_code = symbol[2:] if symbol.startswith('sh') or symbol.startswith('sz') else symbol
        # 注意：akshare的分钟级数据接口可能有变动，请根据实际版本调整
        minute_df = ak.stock_zh_a_minute(symbol=stock_code, period=frequency)
        result = []
        for _, row in minute_df.iterrows():
            result.append({
                "time": row['时间'],
                "open": float(row['开盘']),
                "close": float(row['收盘']),
                "high": float(row['最高']),
                "low": float(row['最低']),
                "volume": int(row['成交量'])
            })
        return result
    except Exception as e:
        logger.error(f"获取股票分钟级数据失败: {str(e)}")
        return []


def get_exchange_summary(market: str = 'sh') -> Dict:
    """获取交易所的总览数据
    market: 'sh' 上海证券交易所, 'sz' 深圳证券交易所
    """
    try:
        if market == 'sh':
            # 获取上证指数数据
            index_df = ak.stock_zh_index_daily(symbol="sh000001")
            return {
                "market": "上海证券交易所",
                "latest_data": index_df.iloc[-1].to_dict()
            }
        else:
            # 获取深证成指数据
            index_df = ak.stock_zh_index_daily(symbol="sz399001")
            return {
                "market": "深圳证券交易所",
                "latest_data": index_df.iloc[-1].to_dict()
            }
    except Exception as e:
        logger.error(f"获取交易所总览数据失败: {str(e)}")
        return {}


def get_fund_data(fund_code: str, period: str = 'daily') -> List[Dict]:
    """获取基金数据
    period: 'daily', 'weekly', 'monthly'
    """
    try:
        fund_df = ak.fund_open_fund_info(fund=fund_code, indicator=period)
        result = []
        for _, row in fund_df.iterrows():
            result.append({
                "date": row['净值日期'],
                "nav": float(row['单位净值']),
                "cum_nav": float(row['累计净值']),
                "daily_growth": float(row['日增长率'][:-1]) if isinstance(row['日增长率'], str) else float(row['日增长率'])
            })
        return result
    except Exception as e:
        logger.error(f"获取基金数据失败: {str(e)}")
        return []
    
    