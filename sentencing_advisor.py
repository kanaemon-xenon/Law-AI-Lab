#!/usr/bin/env python3
case_amount = [3,12,7,1,20]
print("开始批量生成量刑建议")
print("==========================")
for amount in case_amount:
    print(f"当前审理案件，涉案金额：{amount}万元->", end="")
    if amount >=10:
        print("量刑：重刑")
    elif amount >=5:
        print("量刑：重刑")
    else :
        print("量刑：轻刑或无罪")
