#!/usr/bin/env python3
import pandas as pd
data = {
    '案号': ['2024京0101刑初1号','2024京刑初2号','2024京刑初3号','2024京刑初4号'],
    '是否暴力': ['否','是','是','否'],
    '是否认罪': ['是','否','是','否'],
    '罪名': ['盗窃罪','抢劫罪','故意伤害罪','诽谤罪']
}
df = pd.DataFrame(data)
print("全部案件清单：")
print(df)
print("\n" + "="*50 + "\n")
print("所有涉及暴力的案件：")
violent_cases = df[df['是否暴力'] == '是']
print(violent_cases)
print("\n" + "="*50 + "\n")
print("所有不认罪的案件:")
not_guilty_cases = df[df['是否认罪'] == '否']
print(not_guilty_cases)
