#!/usr/bin/env python3
import pandas as pd
df = pd.read_csv('cases.csv')
print("从文件自动读取的全部案件清单：")
print(df)
print("\n" + "="*50)
print("暴力案件清单：")
violent_cases = df[df['是否暴力'] == '是']
print(violent_cases)
avg_amount = df['涉案金额（万元）'].mean()
print(f"\n所有案件的平均涉案金额为：{avg_amount:.2f}万元")
