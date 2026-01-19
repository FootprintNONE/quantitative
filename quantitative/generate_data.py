import random

def generate_price_file(file_path, days=30):
    """
    生成包含随机价格数据的文件
    :param file_path: 保存价格数据的文件路径
    :param days: 生成多少天的价格数据，默认30天
    """
    # 生成30天的随机价格（模拟股票/商品价格，范围100-200，保留2位小数）
    prices = []
    base_price = random.uniform(100, 200)  # 基准价格
    for i in range(days):
        # 每天价格小幅波动（±5%）
        daily_change = random.uniform(-0.05, 0.05)
        price = base_price * (1 + daily_change)
        prices.append(round(price, 2))
        base_price = price  # 下一天基于当天价格波动

    # 将价格写入文件，每行一个价格
    with open(file_path, 'w', encoding='utf-8') as f:
        for price in prices:
            f.write(f"{price}\n")
    
    print(f"价格文件已生成：{file_path}，共{days}天价格数据")

# 生成价格文件（保存为prices.txt）
generate_price_file("prices.txt")