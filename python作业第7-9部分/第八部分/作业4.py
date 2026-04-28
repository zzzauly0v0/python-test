# ============================================================================
# 作业四:综合应用 - 简单的API客户端
# ============================================================================
#
# 任务描述:
# 编写一个简单的API客户端程序,实现以下功能:
# 1. 显示菜单:
#    - 1. 获取所有用户
#    - 2. 获取指定用户信息(输入用户ID)
#    - 3. 获取所有帖子
#    - 4. 获取指定用户的帖子(输入用户ID)
#    - 5. 退出
# 2. 使用while循环让程序可以重复执行
# 3. 根据用户选择执行相应的API调用
# 4. 格式化显示API返回的数据
# 5. 处理错误情况(网络错误、无效输入等)
#
# 要求:
# - 使用函数组织代码
# - 使用requests库发送HTTP请求
# - 使用try-except处理错误
# - 输出格式清晰美观
# - 添加详细的注释

import requests

BASE_URL = "https://jsonplaceholder.typicode.com"
TIMEOUT  = 10

def get(endpoint: str) -> dict | list | None:
    """
    向 BASE_URL + endpoint 发送 GET 请求,返回解析后的 JSON。
    出错时打印提示并返回 None。
    """
    url = f"{BASE_URL}{endpoint}"
    try:
        response = requests.get(url, timeout=TIMEOUT)
        response.raise_for_status()         
        return response.json()

    except requests.exceptions.ConnectionError:
        print("  [错误] 网络连接失败,请检查网络后重试。")
    except requests.exceptions.Timeout:
        print(f"  [错误] 请求超时(>{TIMEOUT}s),服务器无响应。")
    except requests.exceptions.HTTPError as e:
        print(f"  [错误] HTTP 错误:{e}")
    except requests.exceptions.RequestException as e:
        print(f"  [错误] 请求异常:{e}")

    return None


# ============================================================================
# 格式化打印工具
# ============================================================================

def print_divider(char: str = "-", width: int = 48):
    print(char * width)

def print_header(title: str, width: int = 48):
    print_divider("=", width)
    print(f"  {title}")
    print_divider("=", width)

def print_user(user: dict, detail: bool = False):
    """打印单个用户信息"""
    print(f"  ID     : {user.get('id')}")
    print(f"  姓名   : {user.get('name')}")
    print(f"  用户名 : {user.get('username')}")
    print(f"  邮箱   : {user.get('email')}")
    if detail:
        print(f"  电话   : {user.get('phone')}")
        print(f"  网站   : {user.get('website')}")
        addr = user.get("address", {})
        print(f"  城市   : {addr.get('city')}")
        print(f"  公司   : {user.get('company', {}).get('name')}")

def print_post(post: dict):
    """打印单条帖子。"""
    print(f"  帖子ID : {post.get('id')}")
    print(f"  标题   : {post.get('title')}")
    print(f"  内容   : {post.get('body')}")


# 输入校验工具
def input_user_id() -> int | None:
    """
    提示用户输入一个正整数 ID。
    输入非法时打印提示并返回 None。
    """
    raw = input("  请输入用户ID: ").strip()
    if not raw.isdigit() or int(raw) <= 0:
        print("  [错误] 用户ID必须是正整数,请重新选择。")
        return None
    return int(raw)


# 菜单功能函数
def show_all_users():
    """功能1:获取并显示所有用户(简要信息)。"""
    print_header("所有用户列表")
    users = get("/users")
    if not users:
        return

    for user in users:
        print_user(user)
        print_divider()

    print(f"  共 {len(users)} 位用户\n")


def show_user_by_id():
    """功能2:获取并显示指定ID用户的详细信息。"""
    print_header("查询指定用户")
    user_id = input_user_id()
    if user_id is None:
        return

    user = get(f"/users/{user_id}")
    if not user:
        return

    print_divider()
    print_user(user, detail=True)
    print_divider()
    print()


def show_all_posts():
    """功能3:获取并显示所有帖子"""
    print_header("所有帖子列表")
    posts = get("/posts")
    if not posts:
        return

    for post in posts:
        print(f"  [{post.get('id'):>3}] {post.get('title')}")

    print_divider()
    print(f"  共 {len(posts)} 条帖子\n")


def show_posts_by_user():
    """功能4:获取并显示指定用户的所有帖子。"""
    print_header("查询指定用户的帖子")
    user_id = input_user_id()
    if user_id is None:
        return

    posts = get(f"/posts?userId={user_id}")
    if not posts:
        return

    if len(posts) == 0:
        print(f"  用户 {user_id} 没有任何帖子。\n")
        return

    print(f"  用户 {user_id} 共有 {len(posts)} 条帖子:\n")
    for post in posts:
        print_post(post)
        print_divider()
    print()


# 菜单 & 主循环
MENU_ITEMS = [
    ("获取所有用户",           show_all_users),
    ("获取指定用户信息",       show_user_by_id),
    ("获取所有帖子",           show_all_posts),
    ("获取指定用户的帖子",     show_posts_by_user),
    ("退出",                   None),
]

def show_menu():
    """打印主菜单。"""
    print_divider("=")
    print("       📡  API 客户端")
    print_divider("=")
    for idx, (label, _) in enumerate(MENU_ITEMS, start=1):
        print(f"  {idx}. {label}")
    print_divider("=")


def main():
    print("\n欢迎使用 API 客户端！")

    while True:
        show_menu()

        choice = input("请选择功能 (1-5): ").strip()

        # 校验输入是否为合法菜单编号
        if not choice.isdigit() or not (1 <= int(choice) <= len(MENU_ITEMS)):
            print(f"  [错误] 请输入 1 到 {len(MENU_ITEMS)} 之间的数字。\n")
            continue

        choice = int(choice)
        label, func = MENU_ITEMS[choice - 1]

        # 选择退出
        if func is None:
            print("\n感谢使用,再见！\n")
            break

        # 执行对应功能
        print()
        func()


if __name__ == "__main__":
    main()