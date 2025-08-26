#!/usr/bin/env python3
"""
测试脚本：用于调试股票数据爬虫
运行方法：python test_spider.py [股票代码]
例如：python test_spider.py sh600519
"""
import sys
import logging
from history import fetch_sina_daily

# 配置更详细的日志输出
logging.basicConfig(
    level=logging.DEBUG,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    datefmt='%Y-%m-%d %H:%M:%S'
)

def main():
    # 获取命令行参数，默认为贵州茅台(sh600519)
    symbol = sys.argv[1] if len(sys.argv) > 1 else "sh600519"
    
    print(f"\n===== 开始测试股票数据爬虫 - 股票代码: {symbol} =====\n")
    
    try:
        # 调用爬虫函数获取数据
        data = fetch_sina_daily(symbol)
        
        print(f"\n===== 测试结果 =====")
        print(f"返回数据条数: {len(data) if data else 0}")
        
        # 如果有数据，显示前5条记录
        if data:
            print(f"\n前5条数据预览:")
            for i, item in enumerate(data[:5]):
                print(f"{i+1}. 日期: {item['date']}, 开盘: {item['open']}, 收盘: {item['close']}")
        
        # 检查是否返回的是mock数据（通过日期判断）
        if data and len(data) > 0 and data[0].get('date') == "2024-08-15":
            print("\n⚠️ 警告: 当前返回的是模拟数据(mock data)，这表明API请求失败。")
            print("请检查：")
            print("1. 网络连接是否正常")
            print("2. 东方财富API是否可以正常访问")
            print("3. 新浪API的Cookie是否有效（当前使用的是示例Cookie）")
            print("4. 查看上方的详细日志以获取具体的失败原因")
        else:
            print("\n✅ 成功: 返回的是实际API数据，不是模拟数据。")
            
    except Exception as e:
        print(f"\n❌ 测试失败: {str(e)}")
    
    print(f"\n===== 测试结束 =====")

if __name__ == "__main__":
    main()