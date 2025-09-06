#!/usr/bin/env python3
import sys
if len(sys.argv) < 2:
    print("Usage: python dynamic_sentencing.py <金额>")
    sys.exit(1)
crime_amount = float(sys.argv[1])
print(f"正在审理案件，涉案金额：{crime_amount}万元->", end="")
if crime_amount >= 10:
    print("量刑：重刑")
elif crime_amount >=5:
    print("量刑：中刑")
else:
    print("量刑：轻刑或无罪")
