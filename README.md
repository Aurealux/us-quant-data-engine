# us-quant-data-engine

US stock market data collection and processing engine for quantitative trading research.

## 美股量化数据引擎：巴菲特价值投资派

流派：价值投资

## 世界前 10 代表人物

1. 沃伦·巴菲特
2. 本杰明·格雷厄姆
3. 查理·芒格
4. 塞思·卡拉曼
5. 霍华德·马克斯
6. 乔尔·格林布拉特
7. 约翰·邓普顿
8. 沃尔特·施洛斯
9. 莫尼什·帕伯莱
10. 比尔·阿克曼

## 观察池

AAPL, MSFT, BRK.B, GOOGL, AMZN, META, NVDA, JPM, V, MA

## 量化规则

- 高 ROE 与稳定自由现金流
- 低负债
- 宽护城河
- 价格低于内在价值时才买入
- 长期持有，少交易

## 运行

```bash
python3 main.py
```

## 说明

- 这是公开的研究与模拟交易入门代码。
- 不包含真实账户密钥，不会自动下单。
- 先回测和模拟交易，再考虑实盘。
- 不构成投资建议。


## 当前行情模拟交易

GitHub Actions 每 15 分钟运行一次 `paper_trader.py`，只抓当前行情，不下载历史行情。
模拟账户数据保存在本仓库的 `state.json` 和 `paper_log.csv`。
这是模拟交易，不会真实下单。
