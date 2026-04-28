# ============================================================================
# 作业四:综合应用 - 学生成绩管理系统(异常处理版)
# ============================================================================
#
# 任务描述:
# 编写一个学生成绩管理系统,使用异常处理确保程序的健壮性:
# 1. 定义一个StudentScoreManager类
#    - __init__方法:初始化,加载已有成绩数据(如果存在)
#    - load_scores方法:从JSON文件加载成绩,处理文件不存在等异常
#    - save_scores方法:保存成绩到JSON文件,处理写入异常
#    - add_score方法:添加成绩,验证分数范围(0-100),处理异常
#    - get_average方法:计算平均分,处理学生不存在等异常
#    - display_all方法:显示所有学生成绩
# 2. 在主程序中:
#    - 创建StudentScoreManager实例
#    - 添加多个学生的成绩(包括正常和异常情况)
#    - 查询和显示成绩
#    - 处理各种可能的异常
#
# 要求:
# - 使用类组织代码
# - 合理使用异常处理
# - 处理文件操作异常、数据验证异常等
# - 提供友好的错误提示
# - 使用JSON格式存储数据
# - 添加详细的注释
#
# ============================================================================
# 提交要求
# ============================================================================
#
# 1. 每个作业创建一个独立的.py文件,命名为:作业一.py、作业二.py 等
# 2. 代码要符合Python代码规范(命名、缩进、注释等)
# 3. 确保代码可以正常运行
# 4. 完成后可以对照参考答案检查自己的代码
import os 
import json
from typing import Dict, List, Optional

class StudentScoreManager:
    def __init__(self, file: str = "student_scores.json"):
        self.file = file
        self.scores: Dict[str,List[float]] = {}
        self.load_scores()

    def load_scores(self) -> None:
        """从 JSON 文件加载成绩数据,处理文件不存在、权限不足、格式错误等异常"""
        try:
            if not os.path.exists(self.file):
                print(f"文件 '{self.file}' 不存在,将创建新数据库。")
                return

            # 打开json文件并读取数据
            with open(self.file, "r", encoding="utf-8") as f:
                data = json.load(f)
                if isinstance(data, dict):
                    self.scores = {k: (v if isinstance(v, list) else [v]) for k, v in data.items()}
                    print(f" 成功加载 {len(self.scores)} 名学生的成绩记录。")
                else:
                    raise ValueError("JSON 根节点必须为对象(字典)")
        except PermissionError:
            print(f" 权限不足:无法读取文件 '{self.filename}'")
        except json.JSONDecodeError as e:
            print(f" JSON 格式无效 (通常在第 {e.lineno} 行):{e.msg}")
            self.scores = {}  # 损坏则重置为空
        except Exception as e:
            print(f" 加载文件发生未知错误:{e}")
            self.scores = {}

    def save_scores(self) -> bool:
            """保存成绩到 JSON 文件,处理写入异常。成功返回 True,失败返回 False"""
            try:
                with open(self.filename, "w", encoding="utf-8") as f:
                    json.dump(self.scores, f, ensure_ascii=False, indent=2)
                return True
            except PermissionError:
                print(f" 权限不足：无法写入文件 '{self.filename}'")
            except Exception as e:
                print(f" 保存文件失败：{e}")
            return False
    
    def add_score(self, name: str, score: float) -> bool:
        """添加成绩"""
        name = name.strip()
        if not name:
            print("名字不能为空")
            return False
        try:
            score = float(score)
            if not (0 <= score <= 100):
                raise ValueError("分数必须在0 到 100之间")
        except (ValueError, TypeError) as e:
            print(f"格式不对或越界{e}")
            return False

        if name not in self.scores:
            self.scores[name] = []
        self.scores[name].append(score)
        print(f"添加成功{name} -> {score}")

    def get_average(self, name: str) -> Optional[float]:
        """计算指定学生的平均分，处理学生不存在或无成绩的情况"""
        name = name.strip()
        if name not in self.scores:
            print(f" 查询失败：学生 '{name}' 不存在。")
            return None
        
        scores = self.scores[name]
        if not scores:
            print(f" 查询失败：学生 '{name}' 暂无成绩记录。")
            return None

        avg = sum(scores) / len(scores)
        print(f"{name} 的平均分为: {avg:.2f}")
        return avg

    def display_all(self) -> None:
        """格式化显示所有学生成绩及平均分"""
        if not self.scores:
            print(" 当前系统暂无成绩记录。")
            return

        print("\n" + "=" * 50)
        print(f"{'姓名':<10} | {'历史成绩':<22} | {'平均分':<10}")
        print("-" * 50)
        for name, scores in self.scores.items():
            avg = sum(scores) / len(scores)
            scores_str = ", ".join(f"{s:.1f}" for s in scores)
            print(f"{name:<10} | {scores_str:<22} | {avg:<10.2f}")
        print("=" * 50 + "\n")
def main():
    """主程序：实例化对象并全面测试正常流程与异常拦截"""
    print(" 启动学生成绩管理系统\n")
    manager = StudentScoreManager("test_scores.json")

    # 1. 正常添加成绩
    print("--- [测试 1] 正常添加 ---")
    manager.add_score("张三", 85.5)
    manager.add_score("张三", 92.0)
    manager.add_score("李四", 78)
    manager.add_score("王五", 100)

    # 2. 异常输入测试（触发各类验证拦截）
    print("\n--- [测试 2] 异常拦截 ---")
    manager.add_score("赵六", -5)       # 越界
    manager.add_score("孙七", "优秀")   # 非数字
    manager.add_score("  ", 90)         # 空姓名
    manager.add_score("周八", 105.5)    # 越界

    # 3. 查询平均分（含不存在的用户）
    print("\n--- [测试 3] 查询平均分 ---")
    manager.get_average("张三")
    manager.get_average("不存在的同学")

    # 4. 显示全部数据
    print("\n--- [测试 4] 显示全部成绩 ---")
    manager.display_all()

    # 5. 验证文件是否真实生成（可选）
    print(" 数据已持久化至:", os.path.abspath(manager.file))


if __name__ == "__main__":
    main()