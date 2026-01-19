def calculate_5ma_from_file(file_path):
    """
    从文件读取价格列表，用for循环计算5日均线
    :param file_path: 价格文件路径
    :return: 5日均线结果列表（前4天无均线，用None填充）
    """
    # 1. 读取文件中的价格数据
    price_list = []
    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            for line in f:
                # 去除换行符并转换为浮点数
                price = float(line.strip())
                price_list.append(price)
    except FileNotFoundError:
        print(f"错误：未找到文件 {file_path}")
        return []
    except ValueError:
        print("错误：文件中包含非数字的价格数据")
        return []

    # 2. 用for循环计算5日均线
    ma5_list = []
    # 前4天数据不足5个，均线为None
    for i in range(len(price_list)):
        if i < 4:  # 索引从0开始，0-4是前5天，所以0-3（前4天）无均线
            ma5_list.append(None)
        else:
            # 取当前位置及前4个位置的价格求和（共5个）
            total = 0.0
            # 内层for循环计算5天价格总和
            for j in range(i-4, i+1):
                total += price_list[j]
            # 计算平均值（保留2位小数）
            ma5 = round(total / 5, 2)
            ma5_list.append(ma5)

    # 3. 整理结果并输出
    print("日期索引 | 价格 | 5日均线")
    print("-" * 25)
    for idx, (price, ma5) in enumerate(zip(price_list, ma5_list)):
        ma5_str = str(ma5) if ma5 is not None else "——"
        print(f"{idx:6d} | {price:6.2f} | {ma5_str:6}")

    return ma5_list

# 执行计算（读取刚才生成的prices.txt）
if __name__ == "__main__":
    calculate_5ma_from_file("prices.txt")