import backtrader as bt
import tushare as ts
import pandas as pd

# 1. 自定义双均线策略类
class DoubleMA(bt.Strategy):
    # 策略参数（可外部调整）
    params = (
        ('short_period', 5),   # 短期均线周期
        ('long_period', 20),   # 长期均线周期
    )

    def __init__(self):
        # 计算均线指标
        self.short_ma = bt.indicators.SimpleMovingAverage(
            self.data.close, period=self.params.short_period
        )
        self.long_ma = bt.indicators.SimpleMovingAverage(
            self.data.close, period=self.params.long_period
        )
        # 交叉信号（金叉/死叉）
        self.crossover = bt.indicators.CrossOver(self.short_ma, self.long_ma)

    def next(self):
        # 无持仓，且金叉（短期均线上穿长期均线）→ 买入
        if not self.position and self.crossover > 0:
            self.buy(size=100)  # 买入100股
        # 有持仓，且死叉（短期均线下穿长期均线）→ 卖出
        elif self.position and self.crossover < 0:
            self.sell(size=100)  # 卖出100股

# 2. 初始化回测引擎
cerebro = bt.Cerebro()
# 添加策略
cerebro.addstrategy(DoubleMA)

# 3. 获取数据（Tushare需先注册获取token）
ts.set_token('1fa39b49bfb4c7912aaf4c51dad5397b0ed9310fc784015571f6d21f')  # 替换为自己的token，免费注册即可获取
pro = ts.pro_api()
df = pro.daily(ts_code='600519.SH', start_date='20230101', end_date='20231231')
# 调整数据格式（Backtrader要求的格式）
df = df.sort_values('trade_date')
df['datetime'] = pd.to_datetime(df['trade_date'])
df.set_index('datetime', inplace=True)
df.rename(columns={
    'open': 'open', 'high': 'high', 'low': 'low', 
    'close': 'close', 'vol': 'volume'
}, inplace=True)
# 转换为Backtrader数据格式
data = bt.feeds.PandasData(dataname=df)
cerebro.adddata(data)

# 4. 设置初始资金
cerebro.broker.setcash(100000.0)
# 设置手续费（A股万分之2.5）
cerebro.broker.setcommission(commission=0.00025)

# 5. 运行回测
print('初始资金: %.2f' % cerebro.broker.getvalue())
cerebro.run()
print('最终资金: %.2f' % cerebro.broker.getvalue())

# 6. 绘制回测结果
cerebro.plot()