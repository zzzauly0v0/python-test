"""
============================================================================
作业四:综合应用 - 随机抽奖系统
============================================================================

任务描述:
编写一个随机抽奖系统,实现以下功能:
1. 从文件读取参与者名单(每行一个名字)
2. 使用random库随机选择获奖者
3. 可以设置获奖人数
4. 将获奖名单写入文件
5. 显示获奖名单
"""

import random
import os
from datetime import datetime


# ============================================================================
# 文件操作
# ============================================================================

def read_participants(file_path: str) -> list:
    """
    从文件读取参与者名单。

    Args:
        file_path: 参与者名单文件路径

    Returns:
        去重后的参与者列表；文件不存在或为空时返回 []
    """
    if not os.path.exists(file_path):
        print(f"[错误] 文件 '{file_path}' 不存在,请确保文件存在后重新运行。")
        return []

    with open(file_path, "r", encoding="utf-8") as file:
        # 过滤空行,并去除首尾空白字符
        participants = [line.strip() for line in file if line.strip()]

    if not participants:
        print(f"[错误] 文件 '{file_path}' 内容为空,请添加参与者后重新运行。")
        return []

    # 去重,同时保留原有顺序
    seen = set()
    unique_participants = []
    duplicates = []
    for name in participants:
        if name in seen:
            duplicates.append(name)
        else:
            seen.add(name)
            unique_participants.append(name)

    if duplicates:
        print(f"[提示] 发现 {len(duplicates)} 个重复名字,已自动去重:{', '.join(duplicates)}")

    print(f"[信息] 成功读取 {len(unique_participants)} 位参与者。")
    return unique_participants


def write_winners(file_path: str, winners: list):
    """
    将获奖名单写入文件,同时记录抽奖时间。

    Args:
        file_path: 获奖名单输出文件路径
        winners:   获奖者列表
    """
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    with open(file_path, "w", encoding="utf-8") as file:
        file.write(f"抽奖时间:{timestamp}\n")
        file.write(f"获奖人数:{len(winners)}\n")
        file.write("-" * 30 + "\n")
        for rank, winner in enumerate(winners, start=1):
            file.write(f"第 {rank:>2} 名:{winner}\n")
    print(f"[信息] 获奖名单已保存至 '{file_path}'。")


# ============================================================================
# 抽奖逻辑
# ============================================================================

def select_winners(participants: list, winner_num: int) -> list:
    """
    从参与者中随机抽取获奖者。

    Args:
        participants: 参与者列表
        winner_num:   期望获奖人数

    Returns:
        获奖者列表；若 winner_num 超过参与者总数,则全员获奖
    """
    total = len(participants)

    if winner_num <= 0:
        raise ValueError(f"获奖人数必须大于 0,当前输入:{winner_num}")

    if winner_num > total:
        print(f"[警告] 获奖人数 ({winner_num}) 超过参与者总数 ({total}),将全员获奖。")
        winner_num = total

    return random.sample(participants, winner_num)


def get_winner_num(participants: list) -> int:
    """
    交互式获取用户输入的获奖人数,并做合法性校验。

    Args:
        participants: 参与者列表(用于上限校验)

    Returns:
        合法的获奖人数
    """
    total = len(participants)
    while True:
        try:
            num = int(input(f"请输入获奖人数(1 ~ {total}):"))
            if 1 <= num <= total:
                return num
            print(f"[提示] 请输入 1 到 {total} 之间的整数。")
        except ValueError:
            print("[提示] 输入无效,请输入一个整数。")


# ============================================================================
# 展示
# ============================================================================

def display_winners(winners: list):
    """
    在控制台格式化显示获奖名单。

    Args:
        winners: 获奖者列表
    """
    border = "=" * 35
    print(f"\n{border}")
    print(f"{'🎉  恭喜以下获奖者！':^28}")
    print(border)
    for rank, winner in enumerate(winners, start=1):
        print(f"  第 {rank:>2} 名 🏆  {winner}")
    print(f"{border}\n")


# ============================================================================
# 生成示例参与者名单
# ============================================================================

def generate_participants(file_path: str, count: int = 20):
    """
    自动生成示例参与者名单并写入文件(仅用于测试)。

    Args:
        file_path: 输出文件路径
        count:     生成人数,默认 20
    """
    surnames = ["张", "李", "王", "刘", "陈", "杨", "赵", "黄", "周", "吴"]
    first_names = ["伟", "芳", "娜", "秀英", "敏", "静", "丽", "强", "磊", "军", "洋", "勇"]

    # 用集合保证生成的名字不重复
    names: set = set()
    while len(names) < count:
        name = random.choice(surnames) + random.choice(first_names)
        names.add(name)

    participants = list(names)
    with open(file_path, "w", encoding="utf-8") as f:
        f.write("\n".join(participants) + "\n")

    print(f"[信息] 已生成 {len(participants)} 位参与者,保存至 '{file_path}'。")


# ============================================================================
# 主程序入口
# ============================================================================

def main():
    print(f"当前目录:{os.getcwd()}\n")

    participants_file = "participants.txt"
    winners_file = "winners.txt"

    # 若参与者名单不存在,自动生成示例数据
    if not os.path.exists(participants_file):
        print(f"[提示] 未找到 '{participants_file}',正在自动生成示例名单…")
        generate_participants(participants_file)

    # 读取参与者
    participants = read_participants(participants_file)
    if not participants:
        return  # 读取失败,终止程序

    winner_num = get_winner_num(participants)

    # 抽奖
    winners = select_winners(participants, winner_num)

    # 保存结果
    write_winners(winners_file, winners)

    # 展示结果
    display_winners(winners)


if __name__ == "__main__":
    main()