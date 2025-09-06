#!/usr/bin/env python3
import sys
if len(sys.argv) < 2:
    print("Usage: python ds_case.py <案件事实>")
    sys.exit(1)
ds_case = sys.argv[1]
print(f"正在审理案件，案件事实{ds_case}->", end="")
if "暴力" in ds_case:
    print("[具有加重情节]")
else:
    print("过失，酌情减刑")

