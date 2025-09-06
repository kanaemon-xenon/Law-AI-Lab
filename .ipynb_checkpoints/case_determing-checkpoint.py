#!/usr/bin/env python3
my_legal_terms_list = ["意外事件","过于自信","防卫过度","暴力强奸"]
print("案件情节判定：")
print("================")
for string in my_legal_terms_list:
    print(f"当前案件审理，案件事实：{string}致人死亡->", end="")
    if "暴力" in string:
        print("具有加重情节")
    else:
        print("过失，酌情减刑")
