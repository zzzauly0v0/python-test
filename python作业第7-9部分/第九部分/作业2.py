# ============================================================================
# 作业二:用户输入验证 - 安全的用户输入处理
# ============================================================================
#
# 任务描述:
# 编写一个程序,实现安全的用户输入验证功能:
# 1. 编写一个get_positive_int函数
#    - 提示用户输入一个正整数
#    - 使用try-except处理输入错误(ValueError)
#    - 验证输入是否为正整数
#    - 如果输入无效,给出提示并让用户重新输入
#    - 使用循环直到输入有效
# 2. 编写一个get_age函数
#    - 获取用户年龄(0-150之间)
#    - 使用异常处理验证输入
#    - 处理非数字输入和超出范围的情况
# 3. 编写一个get_score函数
#    - 获取用户分数(0-100之间)
#    - 支持小数输入
#    - 使用异常处理验证输入
# 4. 在主程序中测试这些函数
#
# 要求:
# - 使用while循环实现重试机制
# - 捕获ValueError处理输入错误
# - 提供清晰的错误提示
# - 使用KeyboardInterrupt处理用户中断(Ctrl+C)
# - 添加适当的注释

def get_positive_int() -> int:
    """获取用户输入的正整数，使用 try-except 处理非数字及非法值，无效则循环重试"""
    while True:
        try:
            user_input = input("请输入一个正整数: ").strip()
            if not user_input:
                print(" 错误: 输入不能为空，请重新输入。")
                continue
                
            number = int(user_input)
            if number > 0:
                return number
            else:
                print(" 错误: 请输入一个大于 0 的整数。")
                
        except ValueError:
            print(" 错误: 格式无效，请输入纯数字的正整数。")


def get_age() -> int:
    """获取用户年龄(0-150之间)，处理非数字输入和超出范围的情况"""
    while True:
        try:
            user_input = input("请输入您的年龄 (0-150): ").strip()
            if not user_input:
                print(" 错误: 输入不能为空，请重新输入。")
                continue
                
            age = int(user_input)
            if 0 <= age <= 150:
                return age
            else:
                print(" 错误: 年龄必须在 0 到 150 之间。")
                
        except ValueError:
            print(" 错误: 格式无效，请输入有效的整数年龄。")


def get_score() -> float:
    """获取用户分数(0-100之间)，支持小数输入，使用异常处理验证"""
    while True:
        try:
            user_input = input("请输入您的分数 (0-100): ").strip()
            if not user_input:
                print(" 错误: 输入不能为空，请重新输入。")
                continue
                
            score = float(user_input)
            if 0 <= score <= 100:
                return score
            else:
                print(" 错误: 分数必须在 0 到 100 之间。")
                
        except ValueError:
            print(" 错误: 格式无效，请输入有效的数值（支持小数）。")


def main():
    """主程序：测试所有输入验证函数，支持 Ctrl+C 安全退出"""
    while True:
        try:
            print("\n" + "="*30)
            print(" 安全输入验证测试")
            print("="*30)
            
            # 依次调用验证函数
            positive_number = get_positive_int()
            age = get_age()
            score = get_score()

            print("\n 验证通过，结果如下：")
            print(f"  正整数: {positive_number}")
            print(f"  年  龄: {age} 岁")
            print(f"  分  数: {score}")
            print("="*30)
            break  # 全部输入成功后退出主循环

        except KeyboardInterrupt:
            print("\n\n  检测到 Ctrl+C 中断，程序安全退出。")
            break


if __name__ == "__main__":
    main()