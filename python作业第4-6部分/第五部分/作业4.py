# ============================================================================
# 作业四：默认参数与关键字参数
# ============================================================================
#
# 任务描述：
# 编写一个程序，定义以下函数：
# 1. greet(name, greeting="你好", punctuation="！")：
#    使用默认参数，打印问候语
# 2. calculate_discount_price(price, discount=0.1, tax=0.0)：
#    计算折扣后的价格（考虑税费）
# 3. create_student(name, age, grade="未定", city="未知")：
#    创建学生信息字典，使用默认参数
# 4. print_info(title, items, separator=", ", end="\n")：
#    格式化打印信息，使用关键字参数
#
# 在主程序中：
# - 测试每个函数，使用默认参数和提供参数两种情况
# - 演示关键字参数的使用
# - 输出结果
#
# 要求：
# - 理解默认参数的作用
# - 理解关键字参数的使用
# - 添加详细的注释
def greet(name, greeting="你好", punctuation="! "):
    print(f"{greeting}{name}{punctuation}")

def calculate_discount_price(price, discount=0.1, tax=0.0):
    discounted_price = price * (1 - discount)
    total_price = discounted_price * (1 + tax)
    return round(total_price, 2)

def create_student(name, age, grade="未定", city="未知"):
    return {
        "姓名": name,
        "年龄": age,
        "年级": grade,
        "城市": city
    }

def print_info(title, items, separator=", ", end="\n"):
    print(f"{title}: {separator.join(items)}", end=end)

# 主程序测试
if __name__ == "__main__":
    # 测试greet函数
    greet("Alice")
    greet("Bob", greeting="Hello", punctuation=".")

    # 测试calculate_discount_price函数
    print(calculate_discount_price(100))
    print(calculate_discount_price(100, discount=0.2, tax=0.05))

    # 测试create_student函数
    student1 = create_student("Charlie", 20)
    student2 = create_student("Dave", 22, grade="大二", city="上海")
    print(student1)
    print(student2)

    # 测试print_info函数
    print_info("学生名单", ["Alice", "Bob", "Charlie"])
    print_info("成绩单", ["Alice: 90", "Bob: 85"], separator=" | ", end="")
