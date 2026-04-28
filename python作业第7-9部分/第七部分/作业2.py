# ============================================================================
# 作业二：日期时间处理
# ============================================================================
#
# 任务描述：
# 编写一个程序，使用datetime库完成以下任务：
# 1. 获取当前日期和时间
# 2. 格式化显示日期和时间
# 3. 计算两个日期之间的天数差
# 4. 计算某个日期之后N天的日期
# 5. 显示今天是星期几
#
# 要求：
# - 使用datetime库
# - 格式化日期输出
# - 进行日期计算

import datetime
def get_current_datetime() -> datetime.datetime:
    """获取当前日期和时间"""
    return datetime.datetime.now()

def format_datetime(dt: datetime.datetime) -> str:
    """格式化显示日期和时间"""
    return dt.strftime("%Y-%m-%d %H:%M:%S")

def days_between_dates(date1: datetime.date, date2: datetime.date) -> int:
    """计算两个日期之间的天数差"""
    return abs((date2 - date1).days)

def date_after_n_days(base_date: datetime.date, n: int) -> datetime.date:
    """计算某个日期之后N天的日期"""
    return base_date + datetime.timedelta(days=n)

def get_weekday(date: datetime.date) -> str:
    """显示今天是星期几"""
    return date.strftime("%A")

if __name__ == "__main__":
    current_dt = get_current_datetime()
    print(f"当前日期和时间: {format_datetime(current_dt)}")
    
    date1 = datetime.date(2026, 1, 1)
    date2 = datetime.date(2026, 4, 7)
    print(f"{date1}和{date2}之间的天数差: {days_between_dates(date1, date2)}天")
    
    base_date = datetime.date(2026, 1, 1)
    n = 30
    print(f"{base_date}之后{n}天的日期是: {date_after_n_days(base_date, n)}")
    
    today = datetime.date.today()
    print(f"今天是星期几: {get_weekday(today)}")