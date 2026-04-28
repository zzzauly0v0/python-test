# ============================================================================
# 作业一：基础异常处理 - 安全的数值计算
# ============================================================================
#
# 任务描述：
# 编写一个程序，实现安全的数值计算功能：
# 1. 编写一个safe_divide函数，实现安全的除法运算
#    - 接收两个参数：被除数和除数
#    - 使用try-except捕获ZeroDivisionError（除数为0）
#    - 使用try-except捕获TypeError（参数不是数字）
#    - 如果正常计算，返回结果
#    - 如果出错，打印错误信息并返回None
# 2. 编写一个safe_power函数，计算一个数的幂
#    - 接收两个参数：底数和指数
#    - 使用异常处理确保参数是数字
#    - 返回计算结果
# 3. 在主程序中测试这些函数，包括正常情况和异常情况
#
# 要求：
# - 使用try-except捕获具体的异常类型
# - 提供有意义的错误信息
# - 测试多种异常情况
# - 添加适当的注释
import math

def safe_divide(divisor: float, dividend: float) -> float | None:
    """
    安全的除法运算
    """
    try:
        return divisor / dividend
    except ZeroDivisionError as e:
        print(f"错误：无法进行除法运算 - {e}")
        return None
    except TypeError as e:
        print(f"错误：参数类型不正确 - {e}")
        return None

def safe_power(base: float, index: float) -> float | None:
    """
    计算一个数的幂
    """
    try:
        return math.pow(base, index)
    except TypeError as e:
        print(f"错误：参数类型不正确 - {e}")
        return None

if __name__ == "__main__":
    # 测试safe_divide函数
    print(safe_divide(0, 6))  # 应该返回None并打印"无法进行除法运算"
    print(safe_divide(6, 0))  # 应该返回None并打印"无法进行除法运算"
    print(safe_divide("s", 0))  # 应该返回None并打印"参数类型不正确"

    # 测试safe_power函数
    print(safe_power(2, 3))  # 应该返回8.0
    print(safe_power("s", 2))  # 应该返回None并打印"参数类型不正确"
    print(safe_power(0, 2))  # 如果需要处理复数幂，可以考虑使用cmath库
