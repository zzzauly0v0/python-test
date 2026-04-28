# ============================================================================
# 作业三：类型转换练习
# ============================================================================
#
# 任务描述：
# 编写一个程序，实现以下功能：
# 1. 定义以下变量（初始值都是字符串）：
#    - 学号："2024001"
#    - 数学成绩："85"
#    - 语文成绩："90"
#    - 英语成绩："88"
# 2. 将成绩字符串转换为浮点数
# 3. 计算总分和平均分
# 4. 将总分和平均分转换为字符串（保留两位小数）
# 5. 输出格式化的成绩单，包括：
#    - 学号
#    - 各科成绩
#    - 总分
#    - 平均分
#
# 要求：
# - 使用int()、float()、str()进行类型转换
# - 平均分保留两位小数
# - 添加注释说明每个转换步骤
student_id = "2024001"
# 将各科成绩进行转换，转换成浮点数类型的数据
math_grade = float("85")
chinese_grade = float("90")
english_grade = float("88")

# 使用f-string格式化语法，将表达式总体进行保留两位小数处理
total_grade = f"{math_grade + chinese_grade + english_grade:.2f}"
average_grade = f"{((math_grade + chinese_grade + english_grade) / 3):.2f}"

print(f"学号: {student_id}")
print(f"数学成绩: {math_grade:.2f}")
print(f"语文成绩: {chinese_grade:.2f}")
print(f"英语成绩: {english_grade:.2f}")
print(f"总分: {total_grade}")
print(f"平均分: {average_grade}")
