# ============================================================================
# 作业二：处理API响应 - 数据提取
# ============================================================================
#
# 任务描述：
# 编写一个程序，从JSONPlaceholder API获取数据并进行处理：
# 1. 获取所有帖子（posts）
#    URL: https://jsonplaceholder.typicode.com/posts
# 2. 统计帖子总数
# 3. 找出用户ID为1的所有帖子
# 4. 显示前5个帖子的标题
# 5. 找出标题最长的帖子
#
# 要求：
# - 解析JSON响应
# - 使用循环和条件语句处理数据
# - 输出格式清晰

import requests

url = "https://jsonplaceholder.typicode.com/posts"
try:
    response = requests.get(url)
    data = response.json()

    # 统计帖子总数
    total_posts = len(data)
    print(f"帖子总数: {total_posts}")

    # 找出用户ID为1的所有帖子
    user1_posts = [post for post in data if post['userId'] == 1]
    print(f"用户ID为1的帖子数量: {len(user1_posts)}")

    # 显示前5个帖子的标题
    print("前5个帖子的标题:")
    for post in data[:5]:
        print(f"- {post['title']}")

    # 找出标题最长的帖子
    longest_title_post = max(data, key=lambda post: len(post['title']))
    print(f"标题最长的帖子ID: {longest_title_post['id']}, 标题长度: {len(longest_title_post['title'])}")
except requests.exceptions.RequestException as e:
    print(f"请求错误：{e}")