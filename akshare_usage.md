# 使用akshare获取股票数据 - 使用指南

本文档介绍如何在项目中使用akshare库获取股票、基金等金融数据，替代之前的爬虫方式。

## 为什么选择akshare

akshare是一个强大的金融数据接口库，可以一行代码获取股票、基金、债券等多种金融数据，具有以下优点：

- **简单易用**：仅需一行代码即可获取数据
- **数据全面**：支持A股、港股、美股、基金、债券等多种金融数据
- **更新及时**：数据源更新及时，确保数据的时效性
- **免费开源**：完全免费使用，无需付费
- **避免反爬**：使用官方API接口，避免了爬虫被封的风险

## 安装与配置

### 安装akshare

在项目根目录执行以下命令安装akshare及其依赖：

```bash
pip install -r requirements.txt
```

requirements.txt已经包含了akshare和pandas库，所以直接执行上述命令即可。

如果安装较慢，可以使用国内镜像源：

```bash
pip install akshare pandas -i http://mirrors.aliyun.com/pypi/simple/
--trusted-host mirrors.aliyun.com
```

### 环境要求

- Python 3.9+（推荐版本，低版本如3.8也可使用）
- pandas 2.1.0+（推荐版本）

## 功能介绍

项目中新增了以下函数来支持akshare的数据获取功能：

### 1. 获取股票历史日线数据

```python
from history import fetch_sina_daily

# 获取贵州茅台的日线数据（后复权）
data = fetch_sina_daily("sh600519")
print(f"获取到 {len(data)} 条数据")
print("最近一条数据:", data[0] if data else "无数据")
```

参数说明：
- `symbol`: 股票代码，格式为 `sh600519` 或 `sz000001`

返回值：
- 包含date, open, high, low, close, volume字段的字典列表
- 按日期倒序排列（最近的在前面）

### 2. 获取股票基本信息

```python
from history import get_stock_basic_info

# 获取贵州茅台的基本信息
info = get_stock_basic_info("sh600519")
print("股票基本信息:", info)
```

### 3. 获取股票分钟级数据

```python
from history import get_stock_minute_data

# 获取贵州茅台的1分钟K线数据
minute_data = get_stock_minute_data("sh600519", frequency="1")
print(f"获取到 {len(minute_data)} 条分钟级数据")

# 获取5分钟K线数据
five_minute_data = get_stock_minute_data("sh600519", frequency="5")
```

参数说明：
- `symbol`: 股票代码
- `frequency`: 时间周期，可选值为 '1', '5', '15', '30', '60' 分钟

### 4. 获取交易所总览数据

```python
from history import get_exchange_summary

# 获取上海证券交易所总览数据
sh_summary = get_exchange_summary('sh')
print("上海证券交易所数据:", sh_summary)

# 获取深圳证券交易所总览数据
sz_summary = get_exchange_summary('sz')
print("深圳证券交易所数据:", sz_summary)
```

### 5. 获取基金数据

```python
from history import get_fund_data

# 获取易方达蓝筹精选混合基金的日线数据
fund_data = get_fund_data("005827", period="daily")
print(f"获取到 {len(fund_data)} 条基金数据")
print("最近一条基金数据:", fund_data[0] if fund_data else "无数据")
```

参数说明：
- `fund_code`: 基金代码
- `period`: 数据周期，可选值为 'daily', 'weekly', 'monthly'

## 测试功能

项目中提供了测试文件 `test_akshare.py`，可以用来测试各功能是否正常工作：

```bash
python test_akshare.py
```

测试文件包含了对所有新功能的测试用例，可以验证数据获取是否正常。

## 常见问题解决

### 1. 数据获取失败

如果遇到数据获取失败的情况，可能的原因包括：

- 网络连接问题：检查网络连接是否正常
- akshare版本问题：尝试更新akshare到最新版本
- 数据源限制：某些数据源可能有访问限制

如果所有方法都失败，系统会返回mock数据，确保程序能够正常运行。

### 2. 数据格式问题

akshare的接口可能会不定期更新，如果遇到数据格式问题，可以尝试更新akshare到最新版本：

```bash
pip install --upgrade akshare
```

### 3. 关于股票复权

项目中默认使用后复权数据（`adjust="hfq"`），这是量化投资研究中常用的复权方式，能够反映投资者的真实收益率情况。

如果需要使用不同的复权方式，可以修改 `history.py` 中的 `fetch_sina_daily` 函数，将 `adjust` 参数修改为：
- `"qfq"`: 前复权
- `"hfq"`: 后复权
- `""`: 不复权

## 注意事项

1. akshare的数据来源于公开渠道，仅供研究使用，不构成投资建议
2. 使用akshare时请遵守相关网站的爬虫规则和使用条款
3. 大量频繁的请求可能会导致IP被临时限制，建议合理控制请求频率
4. 如果需要更详细的akshare使用文档，可以参考官方文档：https://akshare.readthedocs.io/