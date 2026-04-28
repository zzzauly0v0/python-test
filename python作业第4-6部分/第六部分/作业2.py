# ============================================================================
# 作业二：类的方法 - 银行账户类
# ============================================================================
#
# 任务描述：
# 定义一个BankAccount类，模拟银行账户，包含以下内容：
# 1. __init__方法：初始化账户号、账户名、初始余额（默认0）
# 2. deposit方法：存款（增加余额）
# 3. withdraw方法：取款（减少余额，需要检查余额是否充足）
# 4. get_balance方法：查询余额
# 5. display_info方法：显示账户信息
#
# 在主程序中：
# - 创建一个账户
# - 进行多次存款和取款操作
# - 显示账户信息
#
# 要求：
# - 使用self访问和修改属性
# - 处理余额不足的情况
# - 添加适当的注释

class BankAccount:
    def __init__(self, account_number: str, account_name: str, initial_balance: float = 0.0):
        self.account_number = account_number
        self.account_name = account_name
        self.balance = initial_balance

    def deposit(self, amount: float) -> None:
        """存款，增加余额"""
        if amount > 0:
            self.balance += amount
            print(f" 存款成功!当前余额: {self.balance:.2f}元")
        else:
            print(" 存款金额必须大于0!")

    def withdraw(self, amount: float) -> None:
        """取款，减少余额，检查余额是否充足"""
        if amount > self.balance:
            print(" 余额不足!无法取款")
        elif amount <= 0:
            print(" 取款金额必须大于0!")
        else:
            self.balance -= amount
            print(f" 取款成功!当前余额: {self.balance:.2f}元")

    def get_balance(self) -> float:
        """查询余额"""
        return self.balance

    def display_info(self) -> None:
        """显示账户信息"""
        print(f"账户号: {self.account_number}, 账户名: {self.account_name}, 当前余额: {self.balance:.2f}元")

if __name__ == "__main__":
    account = BankAccount("123456789", "Alice", 1000.0)
    account.display_info()

    account.deposit(500)
    account.withdraw(200)
    account.withdraw(1500) 
    account.deposit(-50)     
    account.withdraw(-30)    