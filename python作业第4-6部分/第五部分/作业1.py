# ============================================================================
# 作业一：函数基础 - 计算器函数
# ============================================================================
#
# 任务描述：
# 编写一个程序，定义以下函数：
# 1. add(a, b)：计算两个数的和
# 2. subtract(a, b)：计算两个数的差
# 3. multiply(a, b)：计算两个数的积
# 4. divide(a, b)：计算两个数的商（注意处理除数为0的情况）
# 5. calculate_bmi(weight, height)：计算BMI指数（体重除以身高的平方）
#
# 在主程序中：
# - 测试每个函数，调用并输出结果
# - 提示用户输入两个数字，调用add函数计算和
# - 提示用户输入体重和身高，调用calculate_bmi函数计算BMI
#
# 要求：
# - 每个函数都要有清晰的注释说明
# - 使用return语句返回结果
# - 处理除数为0的情况
# - 添加适当的注释

def add(a: int | float, b: int | float) -> int | float:
    """返回 a + b"""
    return a + b

def subtract(a: int | float, b: int | float) -> int | float:
    """返回 a - b"""
    return a - b

def multiply(a: int | float, b: int | float) -> int | float:
    """返回 a * b"""
    return a * b

def divide(a: int | float, b: int | float) -> int | float | None:
    """返回 a / b,除数为0时返回 None"""
    if b == 0:
        print("❌ 除数不能为0!")
        return None
    return a / b

def calculate_bmi(weight: float, height: float) -> float:
    """返回 BMI = 体重(kg) / 身高(m)²"""
    return weight / (height ** 2)

# ── 主程序 ────────────────────────────────────────────────────────────────────
if __name__ == "__main__":

    # 测试四个基本运算
    print(f"add(3, 5)        = {add(3, 5)}")
    print(f"subtract(10, 4)  = {subtract(10, 4)}")
    print(f"multiply(6, 7)   = {multiply(6, 7)}")
    print(f"divide(10, 3)    = {divide(10, 3):.2f}")
    print(f"divide(10, 0)    = {divide(10, 0)}")

    # 用户输入两个数，计算和
    print("\n========== 用户计算 ==========")
    a = float(input("输入第一个数："))
    b = float(input("输入第二个数："))
    print(f"{a} + {b} = {add(a, b)}")

    # 用户输入体重身高，计算BMI
    print("\n========== BMI 计算 ==========")
    weight = float(input("输入体重(kg):"))
    height = float(input("输入身高(m):"))
    bmi = calculate_bmi(weight, height)
    print(f"您的 BMI 指数：{bmi:.2f}")

    # 根据BMI判断体重状态
    if bmi < 18.5:
        print("体重状态：偏瘦")
    elif bmi < 24.9:
        print("体重状态：正常")
    elif bmi < 29.9:
        print("体重状态：偏胖")
    else:
        print("体重状态：肥胖")