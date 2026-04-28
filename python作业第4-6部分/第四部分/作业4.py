# ============================================================================
# 作业四：列表与字典结合 - 多学生管理系统
# ============================================================================
#
# 任务描述：
# 编写一个多学生管理系统，实现以下功能：
# 1. 创建一个列表，列表中每个元素是一个字典，存储一个学生的信息
#    （至少包含3个学生的信息）
# 2. 使用for循环遍历列表，打印所有学生的基本信息（姓名、年龄、成绩等）
# 3. 计算所有学生的平均分，并找出平均分最高的学生
# 4. 统计每个等级的人数（优秀、良好、中等、及格、不及格）
# 5. 提示用户输入一个学生姓名，查找并显示该学生的详细信息
# 6. 如果找到，允许用户修改该学生的某科成绩
#
# 要求：
# - 使用列表存储多个字典
# - 使用嵌套循环（外层遍历列表，内层遍历字典）
# - 使用条件语句进行判断和查找
# - 输出格式要清晰美观
# - 添加详细的注释

students = []
i = 1
while True:
    name = input(f"第{i}位 - 输入姓名:")
    age = input(f"第{i}位 - 输入年龄:")
    grade = input(f"第{i}位 - 输入成绩:")

    students.append({
        "姓名": name,
        "年龄": age,
        "成绩": float(grade)
    })

    i += 1

    cont = input("继续添加?(y/n)")
    if cont.lower() != 'y':
        break

# 打印所有学生
for idx, stu in enumerate(students, 1): # 返回的是一个元组(序号, 元素)
    print(f"学生{idx}: {stu}")
# print(students)

# 计算平均分
total = 0
for stu in students:
    total += stu["成绩"]
avg = total / len(students)
print(f"全班平均分：{avg:.2f}")

level_count = {"优秀": 0, "良好": 0, "中等": 0, "及格": 0, "不及格": 0}
for stu in students:
    g = stu["成绩"]
    if g >= 90:
        level_count["优秀"]   += 1
    elif g >= 80:
        level_count["良好"]   += 1
    elif g >= 70:
        level_count["中等"]   += 1
    elif g >= 60:
        level_count["及格"]   += 1
    else:
        level_count["不及格"] += 1

for level, count in level_count.items():    
    print(f"{level}:{count} 人")

search_name = input("请输入要查找的学生姓名")

# 查找学生信息
found = None
for stu in students:
    if stu["姓名"] == search_name:
        found = stu
        break

if found is None:
    print(f"未找到学生:{search_name}")
else:
    print(f"该学生信息:{found}")

    if input("是否修改该学生成绩?(y/n)").lower() == 'y':
        new_grade = float(input("输入新成绩："))
        found["成绩"] = new_grade   # 字典是引用类型，直接修改 found 即修改了列表里的原数据
        print(f"修改成功！{found['姓名']} 的新成绩为：{found['成绩']}")