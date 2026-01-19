import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import mplfinance as mpf
import random
from datetime import datetime, timedelta
import os
from matplotlib import font_manager as fm

# ---------------------- 第一步：生成带K线数据的文件 ----------------------
def generate_stock_kline_file(file_path, days=60):
    """
    生成包含股票K线数据（日期、开盘、最高、最低、收盘）的CSV文件
    :param file_path: 保存路径
    :param days: 生成天数
    """
    # 生成日期序列
    start_date = datetime.now() - timedelta(days=days)
    dates = [start_date + timedelta(days=i) for i in range(days)]
    
    # 生成K线数据（开盘、最高、最低、收盘）
    stock_data = []
    base_price = random.uniform(100, 200)  # 初始基准价
    for date in dates:
        # 模拟开盘价（基于前一天收盘价小幅波动）
        open_price = round(base_price * random.uniform(0.98, 1.02), 2)
        # 模拟最高价、最低价
        high_price = round(open_price * random.uniform(1.0, 1.05), 2)
        low_price = round(open_price * random.uniform(0.95, 1.0), 2)
        # 模拟收盘价
        close_price = round(random.uniform(low_price, high_price), 2)
        
        stock_data.append({
            'date': date.strftime('%Y-%m-%d'),
            'open': open_price,
            'high': high_price,
            'low': low_price,
            'close': close_price
        })
        base_price = close_price  # 下一天基于当天收盘价
    
    # 写入CSV文件
    df = pd.DataFrame(stock_data)
    df.to_csv(file_path, index=False, encoding='utf-8')
    print(f"K线数据文件已生成：{file_path}，共{days}天数据")

# ---------------------- 第二步：读取数据+计算均线+识别金叉死叉 ----------------------
def analyze_stock_data(file_path):
    """
    读取K线数据，计算5/20日均线，识别金叉/死叉点
    """
    # 1. 读取数据
    df = pd.read_csv(file_path)
    # 转换日期格式并设为索引（mplfinance要求）
    df['date'] = pd.to_datetime(df['date'])
    df = df.set_index('date')
    
    # 2. 计算5日均线（MA5）和20日均线（MA20）
    df['ma5'] = df['close'].rolling(window=5).mean().round(2)
    df['ma20'] = df['close'].rolling(window=20).mean().round(2)
    
    # 3. 识别金叉/死叉点
    # 金叉：MA5从下向上穿越MA20（前一天MA5<MA20，当天MA5>MA20）
    # 死叉：MA5从上向下穿越MA20（前一天MA5>MA20，当天MA5<MA20）
    df['ma5_prev'] = df['ma5'].shift(1)  # 前一天的MA5
    df['ma20_prev'] = df['ma20'].shift(1)  # 前一天的MA20
    
    # 标记金叉/死叉（用收盘价位置标注）
    df['golden_cross'] = np.where(
        (df['ma5'] > df['ma20']) & (df['ma5_prev'] < df['ma20_prev']),
        df['close'],
        np.nan
    )
    df['death_cross'] = np.where(
        (df['ma5'] < df['ma20']) & (df['ma5_prev'] > df['ma20_prev']),
        df['close'],
        np.nan
    )
    
    return df

# ---------------------- 第三步：绘制K线+均线+金叉死叉 ----------------------
def plot_kline_with_ma(file_path):
    """
    绘制K线图+5/20日均线，标注金叉/死叉（修复中文显示+legend参数错误）
    """
    # ========== 新增：自动检测并设置 Matplotlib 中文字体 ==========
    def ensure_chinese_font():
        # 候选中文字体名（按优先级）
        candidates = ['Microsoft YaHei', 'SimHei', 'Noto Sans CJK SC', 'Arial Unicode MS']
        available = {f.name for f in fm.fontManager.ttflist}
        for name in candidates:
            if name in available:
                plt.rcParams['font.family'] = 'sans-serif'
                plt.rcParams['font.sans-serif'] = [name]
                plt.rcParams['axes.unicode_minus'] = False
                return name

        # 尝试直接加载常见的 Windows 字体文件
        possible_paths = [r'C:\Windows\Fonts\msyh.ttc', r'C:\Windows\Fonts\msyh.ttf', r'C:\Windows\Fonts\simhei.ttf']
        for p in possible_paths:
            if os.path.exists(p):
                try:
                    fm.fontManager.addfont(p)
                    fm._rebuild()
                except Exception:
                    pass
                # 重新设置使用的字体名（优先 Microsoft YaHei）
                plt.rcParams['font.family'] = 'sans-serif'
                plt.rcParams['font.sans-serif'] = ['Microsoft YaHei']
                plt.rcParams['axes.unicode_minus'] = False
                return p

        # 若都不可用，仍设置 unicode_minus，以减少问题
        plt.rcParams['axes.unicode_minus'] = False
        return None

    ensure_chinese_font()
    
    # 读取并处理数据
    df = analyze_stock_data(file_path)
    
    # 1. 准备绘图参数
    ma5_style = mpf.make_addplot(df['ma5'], color='red', label='MA5(5日均线)')
    ma20_style = mpf.make_addplot(df['ma20'], color='blue', label='MA20(20日均线)')
    golden_cross_style = mpf.make_addplot(df['golden_cross'], type='scatter', 
                                         marker='^', markersize=100, color='green', label='金叉')
    death_cross_style = mpf.make_addplot(df['death_cross'], type='scatter', 
                                         marker='v', markersize=100, color='red', label='死叉')
    
    # 2. 绘制K线图
    fig, axes = mpf.plot(
        df,
        type='candle',
        addplot=[ma5_style, ma20_style, golden_cross_style, death_cross_style],
        title='股票K线图 + 5/20日均线（标注金叉/死叉）',
        ylabel='价格 (元)',
        figratio=(16, 9),
        figscale=1.2,
        style='yahoo',
        volume=False,
        returnfig=True
    )
    
    # 手动添加图例
    axes[0].legend(loc='upper left', fontsize=10)
    
    # 显示图片
    plt.show()

# ---------------------- 执行主程序 ----------------------
if __name__ == "__main__":
    # 生成K线数据文件
    kline_file = "stock_kline_data.csv"
    generate_stock_kline_file(kline_file)
    
    # 绘制带均线和金叉死叉的K线图
    plot_kline_with_ma(kline_file)