#!/usr/bin/env python3
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib import font_manager
import pandas as pd
try:
    font_path = '/usr/share/fonts/truetype/wqy/wqy-microhei.ttc'
    font_prop = font_manager.FontProperties(fname=font_path)
    plt.rcParams['font.family'] = font_prop.get_name()
except:
    plt.rcParams['font.sans-serif'] = ['WenQuanYi Micro Hei', 'SimHei', 'DejaVu Sans']
plt.rcParams['axes.unicode_minus'] = False
df = pd.read_csv('cases.csv')
plt.figure(figsize=(10,6))
df.groupby('罪名')['涉案金额（万元）'].mean().plot(kind='bar')
plt.title('不同罪名的平均涉案金额分析', fontsize=15)
plt.xlabel('罪名')
plt.ylabel('平均涉案金额（万元）')
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig('my_first_chart.png')
print("成功！图表已保存为'my_first_chart.png'")
