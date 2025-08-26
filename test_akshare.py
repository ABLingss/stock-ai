import unittest
import sys
import os
from history import (
    fetch_sina_daily,
    get_stock_basic_info,
    get_stock_minute_data,
    get_exchange_summary,
    get_fund_data
)

class TestAkshareFunctions(unittest.TestCase):
    
    def test_fetch_sina_daily(self):
        """测试获取股票日线数据功能"""
        # 测试获取贵州茅台的日线数据
        symbol = "sh600519"
        data = fetch_sina_daily(symbol)
        self.assertIsInstance(data, list, "返回的数据应该是列表格式")
        
        # 检查数据不为空
        if len(data) > 0:
            # 检查数据格式是否正确
            first_item = data[0]
            self.assertIn("date", first_item, "数据中缺少date字段")
            self.assertIn("open", first_item, "数据中缺少open字段")
            self.assertIn("close", first_item, "数据中缺少close字段")
            self.assertIn("high", first_item, "数据中缺少high字段")
            self.assertIn("low", first_item, "数据中缺少low字段")
            self.assertIn("volume", first_item, "数据中缺少volume字段")
            
            print(f"成功获取 {symbol} 的日线数据，共 {len(data)} 条记录")
            print(f"最近一条记录: {first_item}")
        else:
            print(f"警告：获取 {symbol} 的日线数据返回空列表，可能是因为akshare配置问题或网络问题")
    
    def test_get_stock_basic_info(self):
        """测试获取股票基本信息功能"""
        symbol = "sh600519"
        info = get_stock_basic_info(symbol)
        self.assertIsInstance(info, dict, "返回的信息应该是字典格式")
        
        if info:
            print(f"成功获取 {symbol} 的基本信息")
            # 打印部分关键信息
            key_info = {k: info[k] for k in list(info.keys())[:5]}
            print(f"基本信息预览: {key_info}")
        else:
            print(f"警告：获取 {symbol} 的基本信息返回空字典，可能是因为akshare配置问题或网络问题")
    
    def test_get_exchange_summary(self):
        """测试获取交易所总览数据功能"""
        # 测试获取上海证券交易所数据
        sh_summary = get_exchange_summary('sh')
        self.assertIsInstance(sh_summary, dict, "返回的上海交易所数据应该是字典格式")
        
        if sh_summary:
            print("成功获取上海证券交易所总览数据")
            print(f"市场名称: {sh_summary.get('market')}")
        
        # 测试获取深圳证券交易所数据
        sz_summary = get_exchange_summary('sz')
        self.assertIsInstance(sz_summary, dict, "返回的深圳交易所数据应该是字典格式")
        
        if sz_summary:
            print("成功获取深圳证券交易所总览数据")
            print(f"市场名称: {sz_summary.get('market')}")
    
    def test_get_fund_data(self):
        """测试获取基金数据功能"""
        # 测试获取易方达蓝筹精选混合基金数据
        fund_code = "005827"
        fund_data = get_fund_data(fund_code)
        self.assertIsInstance(fund_data, list, "返回的基金数据应该是列表格式")
        
        if len(fund_data) > 0:
            print(f"成功获取基金 {fund_code} 的数据，共 {len(fund_data)} 条记录")
            print(f"最近一条记录: {fund_data[0]}")
        else:
            print(f"警告：获取基金 {fund_code} 的数据返回空列表，可能是因为akshare配置问题或网络问题")

if __name__ == "__main__":
    # 如果直接运行此文件，则执行所有测试
    unittest.main()