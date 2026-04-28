# ============================================================================
# 作业二：列表综合应用 - 成绩管理系统
# ============================================================================
#
# 任务描述：
# 编写一个成绩管理系统，实现以下功能：
# 1. 创建一个列表存储5个学生的成绩（可以预设或用户输入）
# 2. 计算并输出：总分、平均分、最高分、最低分
# 3. 统计及格人数（成绩&gt;=60）和不及格人数
# 4. 找出所有大于等于90分的成绩，并输出
# 5. 使用循环遍历列表，为每个成绩评定等级：
#    - 90分及以上：优秀
#    - 80-89分：良好
#    - 70-79分：中等
#    - 60-69分：及格
#    - 60分以下：不及格
# 6. 输出格式化的成绩单
#
# 要求：
# - 使用列表的索引访问元素
# - 使用for循环遍历列表
# - 使用条件语句进行判断
# - 使用列表的append()方法（如果需要）
# - 输出格式要清晰美观
students = []
scores = []

# ── 1. 输入5个学生的姓名和成绩 ──────────────────────────────────────────────
for i in range(5):
    while True:
        name = input(f"请输入第{i+1}个学生的姓名:").strip()
        if name:
            break
        print("姓名不能为空，请重新输入！")

    while True:
        score_str = input(f"请输入{name}的成绩(0-100):").strip()
        if score_str.isdigit():
            score = int(score_str)
            if 0 <= score <= 100:
                break
            else:
                print("成绩必须在0到100之间，请重新输入！")
        else:
            print("请输入有效的数字成绩！")

    students.append(name)
    scores.append(score)

# ── 2. 计算总分、平均分、最高分、最低分 ──────────────────────────────────────
total = sum(scores)
average = total / len(scores)
highest = max(scores)
lowest = min(scores)

# ── 3. 统计及格与不及格人数 ───────────────────────────────────────────────────
pass_count = 0
fail_count = 0
for score in scores:
    if score >= 60:
        pass_count += 1
    else:
        fail_count += 1

# ── 4. 找出所有90分及以上的成绩 ───────────────────────────────────────────────
excellent_list = []
for i in range(len(scores)):
    if scores[i] >= 90:
        excellent_list.append(f"{students[i]}({scores[i]}分)")

# ── 5. 评定等级函数 ───────────────────────────────────────────────────────────
def get_grade(score):
    if score >= 90:
        return "优秀"
    elif score >= 80:
        return "良好"
    elif score >= 70:
        return "中等"
    elif score >= 60:
        return "及格"
    else:
        return "不及格"

# ── 6. 输出格式化成绩单 ───────────────────────────────────────────────────────
print("\n")
print("=" * 45)
print("            📋 学生成绩单")
print("=" * 45)
print(f"  {'姓名':<10} {'成绩':^8} {'等级':^8}")
print("-" * 45)

for i in range(len(students)):
    grade = get_grade(scores[i])
    print(f"  {students[i]:<12} {scores[i]:^8} {grade:^8}")

print("=" * 45)
print(f"  总分：    {total} 分")
print(f"  平均分：  {average:.1f} 分")
print(f"  最高分：  {highest} 分")
print(f"  最低分：  {lowest} 分")
print("-" * 45)
print(f"  及格人数：  {pass_count} 人")
print(f"  不及格人数：{fail_count} 人")
print("-" * 45)
if excellent_list:
    print(f"  90分及以上：{'、'.join(excellent_list)}")
else:
    print("  90分及以上：暂无")
print("=" * 45)



