# ============================================================================
# 作业二：函数参数与返回值 - 成绩处理函数
# ============================================================================
#
# 任务描述：
# 编写一个程序，定义以下函数：
# 1. calculate_average(scores)：接收一个成绩列表，计算并返回平均分
# 2. find_max_min(scores)：接收一个成绩列表，返回最高分和最低分（返回两个值）
# 3. count_pass_fail(scores, pass_score=60)：接收成绩列表和及格分数线（默认60），返回及格人数和不及格人数
# 4. get_grade(score)：接收一个分数，返回等级（优秀/良好/中等/及格/不及格）
# 5. process_scores(scores)：接收成绩列表，调用以上函数，返回处理结果（字典形式）
#
# 在主程序中：
# - 创建一个成绩列表
# - 调用process_scores函数处理成绩
# - 输出格式化的成绩报告
#
# 要求：
# - 使用默认参数（pass_score=60）
# - 函数返回多个值（使用元组）
# - 函数返回字典
# - 添加详细的注释

def calculate_average(scores: list) -> float:
    return sum([score for score in scores]) / len(scores)

def find_max_min(socres: list) -> tuple[float, float]:
    return max(socres), min(socres)

def count_pass_fail(scores: list, pass_score=60) -> tuple[int, int]:
    pass_count = len([s for s in scores if s >= pass_score])
    fail_count = len([s for s in scores if s <  pass_score])
    return pass_count, fail_count

def get_grade(score: float) -> str:
    """用字典存等级, if判断分数范围"""
    grades = {
        "优秀":  score >= 90,
        "良好":  90 > score >= 80,
        "中等":  80 > score >= 70,
        "及格":  70 > score >= 60,
        "不及格": score < 60
    }
    # 找到值为True的键
    for grade, condition in grades.items():
        if condition:
            return grade
        
def process_scores(scores: list) -> str:
    """接收成绩列表,返回以上函数,返回处理结果(字典形式)"""
    if not scores:
        return {}
    
    average                = calculate_average(scores)
    max_socre, min_score   = find_max_min(scores)
    pass_count, fail_count = count_pass_fail(scores)

    return {
        "总人数": len(scores),
        "平均分": round(average, 2),
        "最高分": max_socre,
        "最低分": min_score,
        "及格人数": pass_count,
        "不及格人数": fail_count,
        "各分数等级": {score: get_grade(score) for score in scores}
    }

if __name__== "__main__":
    score_list = [92, 85, 73, 61, 58, 90, 77, 45, 88, 63]
    result = process_scores(score_list)

    print("=" * 40)
    print("            成绩报告")
    print("=" * 40)
    print(f"总人数：    {result['总人数']} 人")
    print(f"平均分：    {result['平均分']}")
    print(f"最高分：    {result['最高分']}")
    print(f"最低分：    {result['最低分']}")
    print(f"及格人数：  {result['及格人数']} 人")
    print(f"不及格人数：{result['不及格人数']} 人")
    print("-" * 40)
    print("各分数等级：")
    for score, grade in result["各分数等级"].items():
        print(f"  {score} 分 → {grade}")
    print("=" * 40)