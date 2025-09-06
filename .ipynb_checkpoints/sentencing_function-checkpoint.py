#!/usr/bin/env python3
import sys
def calculate_sentence(amount):
    """
    根据涉案金额生成量刑建议。
    参数：amount （float）- 涉案金额，单位为万元。
    返回：str - 量刑建议的字符串。
    """
    if amount >= 10:
        return "量刑：重刑"
    elif amount >= 5:
        return "量刑：中刑"
    else:
        return "量刑：轻刑或无罪"
if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python sentencing_function.py <金额>")
        sys.exit(1)
    try:
        crime_amount = float(sys.argv[1])
    except ValueError:
        print("错误：金额必须是数字！")
        sys.exit(2)
    if crime_amount < 0:
        print("错误：涉案金额不能为负数！")
        sys.exit(3)    
    result = calculate_sentence(crime_amount)
    print(f"正在审理案件，涉案金额：{crime_amount}万元 -> {result}")
