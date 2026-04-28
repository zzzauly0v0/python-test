# ============================================================================
# 作业一：使用内置库 - 数学计算
# ============================================================================
#
# 任务描述：
# 编写一个程序，使用math库完成以下任务：
# 1. 计算圆的面积（给定半径）
# 2. 计算圆的周长
# 3. 计算一个数的平方根
# 4. 计算一个数的幂
# 5. 使用random库生成随机数（1-100之间）
# 6. 使用random库从列表中随机选择一个元素
#
# 要求：
# - 使用import导入math和random库
# - 使用库中的函数进行计算
# - 输出结果

import math
import random

# 计算圆的面积
def Circuls(radius: int) -> float:
    return math.pi * math.pow(radius, 2)

# 计算圆的周长
def Perimeter(radius: int) -> float:
    return math.pi * 2 * radius

# 计算一个数的平方根
def square_root(n: int) -> float:
    return math.sqrt(n)

# 计算一个数的幂
def power(n: int, pow: int) -> float:
    return math.pow(n, pow)
    
# 随机数
def random_num(n: int):
    return random.randint(1,100)

# 列表中随机随机选择一个元素
def random_element(data: list) -> tuple:
    return random.choice(data)

if __name__ == "__main__":
    Circuls_radius = 5
    print(f"半径为{Circuls_radius}的圆的面积为: {Circuls(Circuls_radius):.2f}")
    print(f"半径为{Circuls_radius}的圆的周长为: {Perimeter(Circuls_radius):.2f}")
    num = 16
    print(f"{num}的平方根为: {square_root(num):.2f}")
    base = 2    
    exponent = 3
    print(f"{base}的{exponent}次幂为: {power(base, exponent):.2f}")
    print(f"生成的随机数为: {random_num(100)}") 
    data = ['apple', 'banana', 'cherry', 'date', 'fig']
    print(f"从列表中随机选择的元素为: {random_element(data)}")  