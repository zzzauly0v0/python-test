# ============================================================================
# 作业三：文件读写 - 学生信息管理
# ============================================================================
#
# 任务描述：
# 编写一个程序，实现以下功能：
# 1. 创建一个学生信息列表（至少3个学生）
# 2. 将学生信息写入文件（每个学生一行，信息用逗号分隔）
# 3. 从文件读取学生信息
# 4. 解析并显示学生信息
# 5. 在文件末尾追加新学生信息
#
# 要求：
# 文件格式示例：
# 张三,20,85,90,88
# 李四,19,92,88,90
#
# - 使用open()函数打开文件
# - 使用write()写入文件
# - 使用read()或readlines()读取文件
# - 处理文件编码（utf-8）
# - 使用with语句（推荐）或记得关闭文件
import os
import sys

if __name__ == "__main__":
    # 创建学生信息列表
    students = [
        "张三,20,85,90,88",
        "李四,19,92,88,90",
        "王五,21,78,85,80"
    ]
    # python的版本
    print(f"Python版本:{sys.version.split()[0]}")
    # 命令行参数
    print(f"命令行参数: {sys.argv}")
    # 获取当前工作目录
    print(f"当前工作目录: {os.getcwd()}")
    if os.path.exists("students.txt"):
        print("文件已存在，将覆盖原文件。")
    else :
        print("文件不存在，将创建新文件。")

    # 将学生信息写入文件
    with open("students.txt", "w", encoding="utf-8") as file:
        for student in students:
            file.write(student + "\n")
    
    # 从文件读取学生信息
    with open("students.txt", "r", encoding="utf-8") as file:
        lines = file.readlines()
    
    # 解析并显示学生信息
    print("学生信息:")
    for line in lines:
        name, age, score1, score2, score3 = line.strip().split(",")
        print(f"姓名: {name}, 年龄: {age}, 成绩1: {score1}, 成绩2: {score2}, 成绩3: {score3}")
    
    # 在文件末尾追加新学生信息 a为追加模式
    new_student = "赵六,22,88,90,92"
    with open("students.txt", "a", encoding="utf-8") as file:
        file.write(new_student + "\n")
    
    print("\n已追加新学生信息。")