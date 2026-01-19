import tushare as ts
import pandas as pd

# 1. 设置你的token（替换成自己的！）
ts.set_token('1fa39b49bfb4c7912aaf4c51dad5397b0ed9310fc784015571f6d21f')

# 2. 初始化接口
pro = ts.pro_api()

# 3. 获取股票日K线数据
# 参数说明：
# ts_code：股票代码（上证：6位数字+.SH，深证：6位数字+.SZ，如茅台：600519.SH）
# start_date/end_date：日期格式YYYYMMDD
# adj：复权类型（None：不复权，qfq：前复权，hfq：后复权）
df = pro.daily(
    ts_code='600519.SH',  # 贵州茅台
    start_date='20250101',
    end_date='20251231',
    adj='qfq'  # 前复权（推荐，消除除权除息影响）
)

# 4. 数据整理（Tushare返回的数据默认按日期降序，需反转）
df['trade_date'] = pd.to_datetime(df['trade_date'])  # 转换日期格式
df = df.sort_values('trade_date').reset_index(drop=True)  # 按日期升序排列

# 5. 查看数据（核心字段：开盘open、最高high、最低low、收盘close、成交量vol）
print("贵州茅台2025年日K线数据：")
print(df[['trade_date', 'open', 'high', 'low', 'close', 'vol']].head())

# 6. 保存数据到CSV文件（方便后续分析）
df.to_csv('maotai_daily_kline.csv', index=False, encoding='utf-8-sig')
print("数据已保存到 maotai_daily_kline.csv")