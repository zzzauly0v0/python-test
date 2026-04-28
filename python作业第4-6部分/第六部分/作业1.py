# ============================================================================
# 作业一：类的基础 - 学生类
# ============================================================================
#
# 任务描述：
# 定义一个Student类，包含以下内容：
# 1. __init__方法：初始化学生的姓名、年龄、学号
# 2. display_info方法：显示学生的基本信息
# 3. set_score方法：设置学生的数学、语文、英语成绩
# 4. calculate_average方法：计算学生的平均分
# 5. get_grade方法：根据平均分返回等级
#
# 在主程序中：
# - 创建至少2个Student实例
# - 调用各个方法测试功能
# - 显示所有学生的信息
#
# 要求：
# - 正确使用self参数
# - 在方法中访问和修改实例属性
# - 添加适当的注释

class Student:
    def __init__(self, name: str, age: int, id: str):
        self.name = name
        self.age  = age
        self.id   = id
    
    def display_info(self):
        print(f"姓名: {self.name}, 年龄: {self.age}岁, 学号: {self.id}")

    def set_score(self, math: float, chinese: float, english: float):
        self.math = math
        self.chinese = chinese
        self.english = english
    def calculate_average(self) -> float:
        return (self.math + self.chinese + self.english) / 3
    def get_grade(self) -> str:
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

if __name__ == "__main__":
    student1 = Student("Alice", 20, "S001")
    student2 = Student("Bob", 22, "S002")

    student1.set_score(95, 88, 92)
    student2.set_score(78, 85, 80)

    student1.display_info()
    print(f"平均分: {student1.calculate_average():.2f}, 等级: {student1.get_grade()}")

    student2.display_info()
    print(f"平均分: {student2.calculate_average():.2f}, 等级: {student2.get_grade()}")
