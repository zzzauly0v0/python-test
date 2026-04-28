# ============================================================================
# 作业一:使用requests库 - GET请求
# ============================================================================
#
# 任务描述:
# 编写一个程序，使用requests库完成以下任务:
# 1. 发送GET请求到JSONPlaceholder API获取用户列表
#    URL: https://jsonplaceholder.typicode.com/users
# 2. 打印响应状态码
# 3. 解析JSON响应数据
# 4. 显示前3个用户的姓名和邮箱
# 5. 发送GET请求获取单个用户信息
#    URL: https://jsonplaceholder.typicode.com/users/1
# 6. 显示该用户的详细信息
#
# 要求:
# - 使用requests.get()发送GET请求
# - 使用response.json()解析JSON数据
# - 处理可能的错误（如网络错误）
# - 添加适当的注释

import requests

url = "https://jsonplaceholder.typicode.com/users"
try:
    response = requests.get(url)
    print(f"响应状态码: {response.status_code}")

    data = response.json()
    # 显示前三个用户的姓名和邮箱
    print("前三个用户的姓名和邮箱:")
    for user in data[:3]:
        print(f"姓名: {user['name']}, 邮箱: {user['email']}")

    # 获取单个用户信息
    user_url = "https://jsonplaceholder.typicode.com/users/1"
    user_response = requests.get(user_url)
    
    user = user_response.json()
    print("-" * 60)
    print(f"用户ID:{user['id']}")
    print(f"姓名:{user['name']}")
    print(f"用户名:{user['username']}")
    print(f"邮箱:{user['email']}")
    print(f"电话:{user['phone']}")
    print(f"网站:{user['website']}")
    print(f"地址:{user['address']['street']}, {user['address']['city']}")

except requests.exceptions.RequestException as e:
    print(f"请求错误：{e}")
except Exception as e:
    print(f"发生错误：{e}")