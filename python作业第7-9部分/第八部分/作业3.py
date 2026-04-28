# ============================================================================
# 作业三:POST请求 - 创建数据
# ============================================================================
#
# 任务描述:
# 编写一个程序，使用POST请求创建新数据:
# 1. 使用POST请求创建一个新帖子
#    URL: https://jsonplaceholder.typicode.com/posts
# 2. 请求体包含:title、body、userId
# 3. 打印响应状态码和响应数据
# 4. 验证返回的数据是否包含提交的数据
#
# 要求:
# - 使用requests.post()发送POST请求
# - 使用json参数传递数据
# - 处理响应数据
# - 添加适当的注释
import requests
url = "https://jsonplaceholder.typicode.com/posts"
post_data = {
    "title": "foo",
    "body": "bar",
    "userId": 1
}

try:
    response = requests.post(url, json=post_data)
    print(f"响应状态码: {response.status_code}")
    response_data = response.json()
    print(f"响应数据: {response_data}")

    print(f"帖子ID:{response_data.get('id', 'N/A')}")
    print(f"标题:{response_data.get('title', 'N/A')}")
    print(f"内容:{response_data.get('body', 'N/A')}")
    print(f"用户ID:{response_data.get('userId', 'N/A')}")
    # 验证数据

    if response_data.get('title') == post_data['title'] and \
       response_data.get('body') == post_data['body'] and \
       response_data.get('userId') == post_data['userId']:
        print("验证成功: 返回的数据包含提交的数据。")
    
except requests.exceptions.RequestException as e:
    print(f"请求错误:{e}")