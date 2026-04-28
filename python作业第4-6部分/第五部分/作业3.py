# ============================================================================
# 作业三：函数综合应用 - 学生管理系统
# ============================================================================
#
# 任务描述：
# 编写一个学生管理系统,定义以下函数：
# 1. create_student(name, age, scores)：创建并返回一个学生字典
# 2. calculate_student_average(student)：计算学生的平均分并更新字典
# 3. get_student_grade(student)：根据平均分判断等级并更新字典
# 4. display_student_info(student)：格式化显示学生信息
# 5. add_student(students_list, name, age, scores)：向学生列表添加新学生
# 6. find_student(students_list, name)：在学生列表中查找指定姓名的学生
# 7. get_class_average(students_list)：计算班级平均分
#
# 在主程序中：
# - 创建一个空的学生列表
# - 使用循环添加至少3个学生
# - 显示所有学生信息
# - 查找并显示指定学生的信息
# - 显示班级平均分
#
# 要求：
# - 使用函数组织代码
# - 函数之间可以相互调用
# - 使用列表和字典存储数据
# - 添加详细的注释

def create_student(name: str, age: int, scores: dict) -> dict:
    """
    创建并返回一个学生字典
    
    参数:
        name:   姓名
        age:    年龄
        scores: 学科成绩字典,如 {"语文": 90, "数学": 85, "英语": 78}
    """
    return {
        "姓名":   name,
        "年龄":   age,
        "学科成绩": scores
    }


def calculate_student_average(student: dict) -> dict:
    """计算平均分,更新字典后返回该学生字典"""
    scores = student["学科成绩"]
    avg = sum(scores.values()) / len(scores)        
    student["平均成绩"] = round(avg, 2)
    return student


def get_student_grade(student: dict) -> dict:
    """根据平均分判断等级,更新字典后返回该学生字典"""
    avg = student.get("平均成绩")

    # 若还没计算平均分,先计算
    if avg is None:
        calculate_student_average(student)
        avg = student["平均成绩"]

    if avg >= 90:
        grade = "优秀"
    elif avg >= 80:
        grade = "良好"
    elif avg >= 70:
        grade = "中等"
    elif avg >= 60:
        grade = "及格"
    else:
        grade = "不及格"

    student["等级"] = grade
    return student


def display_student_info(student: dict) -> None:
    """格式化显示单个学生的完整信息"""
    print(f"  姓名：{student['姓名']}　年龄：{student['年龄']} 岁")
    print(f"  学科成绩：", end="")
    subject_str = "　".join(f"{k}:{v}" for k, v in student["学科成绩"].items())
    print(subject_str)
    print(f"  平均分：{student.get('平均成绩', '未计算')}　等级：{student.get('等级', '未评定')}")


def add_student(students_list: list, name: str, age: int, scores: dict) -> None:
    """创建学生并计算平均分和等级,然后加入列表"""
    student = create_student(name, age, scores) # 返回的是新添加的学生字典
    calculate_student_average(student) 
    get_student_grade(student)
    students_list.append(student)


def find_student(students_list: list, name: str) -> dict | None:
    """
    在列表中查找指定姓名的学生
    找到返回该学生字典,找不到返回 None
    """
    for student in students_list:
        if student["姓名"] == name:
            return student
    return None    


def get_class_average(students_list: list) -> float | None:
    """
    计算班级所有学生的平均分
    列表为空时返回 None,避免除以零
    """
    if not students_list:
        return None
    total = sum(s.get("平均成绩", 0) for s in students_list)
    return round(total / len(students_list), 2)


# ── 主程序 ──────────────────────────────────────────────
if __name__ == "__main__":
    students = []   # 空学生列表

    # 批量添加学生数据
    students_data = [
        ("张伟", 18, {"语文": 92, "数学": 88, "英语": 95}),
        ("李娜", 17, {"语文": 78, "数学": 91, "英语": 82}),
        ("王磊", 19, {"语文": 65, "数学": 70, "英语": 58}),
    ]

    for name, age, scores in students_data:
        add_student(students, name, age, scores)

    # 显示所有学生信息(这里借助了ai)
    print("=" * 45)
    print("           📋 全班学生信息")
    print("=" * 45)
    for student in students:
        display_student_info(student)
        print("-" * 45)

    # 查找指定学生
    search_name = "李娜"
    print(f"\n🔍 查找学生：{search_name}")
    found = find_student(students, search_name)
    if found:
        display_student_info(found)
    else:
        print(f"  未找到学生：{search_name}")

    # 显示班级平均分
    class_avg = get_class_average(students)
    print(f"\n📊 班级平均分：{class_avg}")
    print("=" * 45)
