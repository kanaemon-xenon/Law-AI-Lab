#!/usr/bin/env python3
"""
终极诊断脚本：测试API与路由
"""
import requests
import json

def test_api():
    """测试后端API接口"""
    url = 'http://localhost:5000/api/radbruch'
    data = {'moral': 0.8, 'efficacy': 0.9}
    
    try:
        response = requests.post(url, json=data, timeout=5)
        print("=== API测试结果 ===")
        print(f"状态码: {response.status_code}")
        print(f"响应内容: {response.text}")
        
        if response.status_code == 200:
            result = response.json()
            print(f"有效性: {result.get('validity')}")
            print(f"原因: {result.get('reason')}")
            
    except Exception as e:
        print(f"API测试失败: {e}")

def test_demo_page():
    """测试前端演示页面"""
    url = 'http://localhost:5000/radbruch-demo'
    
    try:
        response = requests.get(url, timeout=5)
        print("\\n=== 页面测试结果 ===")
        print(f"状态码: {response.status_code}")
        if response.status_code == 200:
            print("页面加载成功")
            # 检查页面是否包含关键元素
            if 'moralSlider' in response.text:
                print("✅ 滑块组件检测到")
            else:
                print("❌ 滑块组件未找到")
        else:
            print("页面加载失败")
            
    except Exception as e:
        print(f"页面测试失败: {e}")

if __name__ == '__main__':
    test_api()
    test_demo_page()
