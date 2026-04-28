# ============================================================================
# 作业四：综合应用 - 学生管理系统(类版)
# ============================================================================
#
# 任务描述：
# 定义一个Student类和一个StudentManager类：
#
# Student类：
# 1. __init__方法：初始化学生信息
# 2. calculate_average方法：计算平均分
# 3. get_grade方法：获取等级
# 4. display_info方法：显示学生信息
#
# StudentManager类：
# 1. __init__方法：初始化学生列表(空列表)
# 2. add_student方法：添加学生
# 3. find_student方法：查找学生
# 4. display_all方法：显示所有学生
# 5. get_class_average方法：计算班级平均分
#
# 在主程序中：
# - 创建StudentManager实例
# - 添加多个学生
# - 显示所有学生信息
# - 查找并显示指定学生
# - 显示班级平均分
#
# 要求：
# - 使用类组织代码
# - 一个类管理多个对象
# - 添加详细的注释


class Student:
    """学生类,用于存储和处理单个学生的信息"""

    def __init__(self, name, student_id, scores):
        """
        初始化学生信息
        参数：
            name: 学生姓名(字符串)
            student_id: 学号(字符串)
            scores: 各科成绩(字典,键为科目名,值为分数)
        """
        self.name = name
        self.student_id = student_id
        self.scores = scores  

    def calculate_average(self):
        """
        计算该学生所有科目的平均分
        返回：
            平均分(浮点数),如果没有成绩则返回0
        """
        if not self.scores:
            return 0
        total = sum(self.scores.values())
        return total / len(self.scores)

    def get_grade(self):
        """
        根据平均分获取等级评定
        返回：
            等级字符串
        """
        avg = self.calculate_average()
        if avg >= 90:
            return "A"
        elif avg >= 80:
            return "B"
        elif avg >= 70:
            return "C"
        elif avg >= 60:
            return "D"
        else:
            return "F"

    def display_info(self):
        """显示该学生的完整信息,包括姓名、学号、各科成绩、平均分和等级"""
        print(f"  姓名: {self.name}")
        print(f"  学号: {self.student_id}")
        print(f"  各科成绩:")
        for subject, score in self.scores.items():
            print(f"    {subject}: {score}")
        print(f"  平均分: {self.calculate_average():.2f}")
        print(f"  等级: {self.get_grade()}")


class StudentManager:
    """学生管理类,用于管理多个学生对象"""

    def __init__(self):
        """初始化学生管理器,创建一个空的学生列表"""
        self.students = []  # 用列表存储Student对象

    def add_student(self, student):
        """
        添加学生到管理系统
        参数：
            student: Student对象
        返回：
            添加成功返回True,学号重复返回False
        """
        # 检查学号是否已存在,避免重复添加
        for s in self.students:
            if s.student_id == student.student_id:
                print(f"[提示] 学号 '{student.student_id}' 已存在,添加失败")
                return False

        self.students.append(student)
        print(f"[添加] 学生 '{student.name}'(学号: {student.student_id})已添加")
        return True

    def find_student(self, keyword):
        """
        根据姓名或学号查找学生
        参数：
            keyword: 查找关键字(姓名或学号)
        返回：
            匹配的Student对象,未找到则返回None
        """
        for student in self.students:
            if student.name == keyword or student.student_id == keyword:
                return student
        return None

    def remove_student(self, student_id):
        """
        根据学号移除学生
        参数：
            student_id: 要移除的学生学号
        返回：
            移除成功返回True,未找到返回False
        """
        for student in self.students:
            if student.student_id == student_id:
                self.students.remove(student)
                print(f"[移除] 学生 '{student.name}'(学号: {student_id})已移除")
                return True
        print(f"[提示] 未找到学号为 '{student_id}' 的学生")
        return False

    def display_all(self):
        """显示所有学生的详细信息"""
        if not self.students:
            print("系统中暂无学生记录。")
            return

        print("\n" + "=" * 50)
        print(f"  学生管理系统 - 共 {len(self.students)} 名学生")
        print("=" * 50)

        for i, student in enumerate(self.students, 1):
            print(f"\n--- 第 {i} 名学生 ---")
            student.display_info()

        print("\n" + "=" * 50)

    def get_class_average(self):
        """
        计算班级所有学生的总平均分
        返回：
            班级平均分(浮点数),无学生时返回0
        """
        if not self.students:
            return 0
        total_avg = sum(s.calculate_average() for s in self.students)
        return total_avg / len(self.students)

    def get_subject_average(self, subject):
        """
        计算某一科目的班级平均分
        参数：
            subject: 科目名称
        返回：
            该科目的班级平均分(浮点数)
        """
        scores = []
        for student in self.students:
            if subject in student.scores:
                scores.append(student.scores[subject])

        if not scores:
            return 0
        return sum(scores) / len(scores)


# ======================== 主程序 ========================
if __name__ == "__main__":
    # 1. 创建学生管理器实例
    manager = StudentManager()

    # 2. 添加多个学生
    print("--- 添加学生 ---")
    s1 = Student("张三", "2024001", {"语文": 85, "数学": 92, "英语": 78})
    s2 = Student("李四", "2024002", {"语文": 90, "数学": 88, "英语": 95})
    s3 = Student("王五", "2024003", {"语文": 72, "数学": 65, "英语": 70})
    s4 = Student("赵六", "2024004", {"语文": 55, "数学": 48, "英语": 60})

    manager.add_student(s1)
    manager.add_student(s2)
    manager.add_student(s3)
    manager.add_student(s4)

    # 测试重复学号添加
    s_dup = Student("重复测试", "2024001", {"语文": 100})
    manager.add_student(s_dup)

    # 3. 显示所有学生信息
    print("\n--- 所有学生信息 ---")
    manager.display_all()

    # 4. 查找并显示指定学生
    print("\n--- 查找学生 ---")

    # 按姓名查找
    target = manager.find_student("李四")
    if target:
        print("按姓名查找 '李四' 的结果:")
        target.display_info()
    else:
        print("未找到该学生")

    # 按学号查找
    print()
    target2 = manager.find_student("2024003")
    if target2:
        print("按学号查找 '2024003' 的结果:")
        target2.display_info()
    else:
        print("未找到该学生")

    # 查找不存在的学生
    print()
    target3 = manager.find_student("不存在")
    if target3:
        target3.display_info()
    else:
        print("按姓名查找 '不存在' 的结果: 未找到该学生")

    # 5. 显示班级平均分
    print("\n--- 班级平均分 ---")
    print(f"班级总平均分: {manager.get_class_average():.2f}")
    print(f"语文平均分: {manager.get_subject_average('语文'):.2f}")
    print(f"数学平均分: {manager.get_subject_average('数学'):.2f}")
    print(f"英语平均分: {manager.get_subject_average('英语'):.2f}")

    # 6. 移除学生并再次查看
    print("\n--- 移除学生 ---")
    manager.remove_student("2024004")
    manager.remove_student("9999999") 

    print("\n--- 移除后的学生信息 ---")
    manager.display_all()
    print(f"\n移除后班级总平均分: {manager.get_class_average():.2f}")
