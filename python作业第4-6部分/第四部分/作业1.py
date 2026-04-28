# ============================================================================
# 作业一：列表操作基础
# ============================================================================
#
# 任务描述：
# 编写一个程序，实现以下功能：
# 1. 创建一个空列表，用于存储学生姓名
# 2. 使用循环提示用户输入5个学生的姓名，并添加到列表中
# 3. 使用for循环遍历列表，打印所有学生姓名
# 4. 计算并打印列表的长度
# 5. 提示用户输入一个要查找的姓名，判断该姓名是否在列表中
# 6. 如果存在，打印该姓名在列表中的位置（索引）
#
# 要求：
# - 使用列表的append()方法添加元素
# - 使用len()函数获取列表长度
# - 使用in关键字判断元素是否存在
# - 使用index()方法查找索引（如果存在）
# - 添加适当的注释

students = []
# 循环输入
for i in range(0, 5):
    while True:
        name = input("请输入学生姓名:").strip()
        if name:  # 非空判断
            students.append(name)
            break
        else:
            print("姓名不能为空，请重新输入！")

print("\n")
# 列表长度
length = len(students)
print(f"列表长度:{length}\n")
# 循环打印列表中的信息
for names in students:
    print(f"姓名{names}")

search_name = input("请输入要查找的姓名:").strip()
if search_name:  # 查找时也加上非空判断
    if search_name in students:
        print("找到了")
        student_id = students.index(search_name)
        print(f"位置是:{student_id + 1}")
    else:
        print("未找到该学生")
else:
    print("查找姓名不能为空")
