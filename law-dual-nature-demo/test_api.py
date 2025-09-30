import requests
import json
test_data = {
    "moral":0.8,
    "efficacy":0.9
}
try:
    response = requests.post('http://localhost:5000/api/radbruch', headers={'Content-Type':'application/json'}, data=json.dumps(test_data))
    print(f"HTTP状态码:{response.status_code}")
    print("响应内容：")
    print(json.dumps(response.json(), indent=2, ensure_ascii=False))
except requests.exceptions.ConnectionError:
    print("连接失败！请确认Gunicorn服务器是否运行在localhost：5000")
except Exception as e:
    print(f"发生错误: {e}")
