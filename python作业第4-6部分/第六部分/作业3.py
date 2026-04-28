# ============================================================================
# 作业三：类的综合应用 - 购物车类
# ============================================================================
#
# 任务描述：
# 定义一个ShoppingCart类,模拟购物车,包含以下内容：
# 1. __init__方法：初始化购物车（空列表)
# 2. add_item方法：添加商品到购物车（商品信息用字典存储)
# 3. remove_item方法：从购物车移除商品
# 4. calculate_total方法：计算购物车总价
# 5. display_cart方法：显示购物车内容
# 6. clear_cart方法：清空购物车
#
# 在主程序中：
# - 创建一个购物车实例
# - 添加多个商品
# - 显示购物车
# - 计算总价
# - 移除某个商品
# - 再次显示购物车和总价
#
# 要求：
# - 使用列表和字典存储数据
# - 在方法中使用self访问属性
# - 添加适当的注释


class ShoppingCart:
    """购物车类,用于管理购物车中的商品"""

    def __init__(self):
        """初始化购物车,创建一个空的商品列表"""
        self.items = []  # 用列表存储商品,每个商品是一个字典

    def add_item(self, name, price, quantity=1):
        """
        添加商品到购物车
        参数：
            name: 商品名称（字符串)
            price: 商品单价（数字)
            quantity: 商品数量（整数,默认为1)
        """
        # 检查购物车中是否已有同名商品,如果有则增加数量
        for item in self.items:
            if item["name"] == name:
                item["quantity"] += quantity
                print(f"[更新] 商品 '{name}' 数量已更新为 {item['quantity']}")
                return

        # 如果没有同名商品,新增一条商品记录
        new_item = {
            "name": name,
            "price": price,
            "quantity": quantity
        }
        self.items.append(new_item)
        print(f"[添加] 商品 '{name}' 已加入购物车（单价: {price:.2f} 元,数量: {quantity})")

    def remove_item(self, name):
        """
        从购物车移除指定名称的商品
        参数：
            name: 要移除的商品名称
        返回：
            移除成功返回True,商品不存在返回False
        """
        for item in self.items:
            if item["name"] == name:
                self.items.remove(item)
                print(f"[移除] 商品 '{name}' 已从购物车移除")
                return True

        print(f"[提示] 商品 '{name}' 不在购物车中,无法移除")
        return False

    def calculate_total(self):
        """
        计算购物车中所有商品的总价
        返回：
            总价（浮点数)
        """
        total = 0
        for item in self.items:
            total += item["price"] * item["quantity"]
        return total

    def display_cart(self):
        """显示购物车中所有商品的详细信息"""
        if not self.items:
            print("购物车为空,快去挑选商品吧！")
            return

        print("\n" + "=" * 60)
        print(f"{'商品名称':<15}{'单价(元)':<12}{'数量':<8}{'小计(元)':<12}")
        print("-" * 60)

        for item in self.items:
            subtotal = item["price"] * item["quantity"]
            print(f"{item['name']:<15}{item['price']:<12.2f}{item['quantity']:<8}{subtotal:<12.2f}")

        print("-" * 60)
        print(f"{'合计':<35}{self.calculate_total():<12.2f}")
        print("=" * 60)

    def clear_cart(self):
        """清空购物车中的所有商品"""
        self.items.clear()
        print("[清空] 购物车已清空")


# ======================== 主程序 ========================
if __name__ == "__main__":
    # 1. 创建购物车实例
    cart = ShoppingCart()

    # 2. 添加多个商品到购物车
    print("--- 开始添加商品 ---")
    cart.add_item("Python编程入门", 59.90, 1)
    cart.add_item("机械键盘", 299.00, 1)
    cart.add_item("USB数据线", 15.50, 3)
    cart.add_item("笔记本", 8.00, 5)
    cart.add_item("机械键盘", 299.00, 1) 

    # 3. 显示购物车内容
    print("\n--- 当前购物车 ---")
    cart.display_cart()

    # 4. 计算并打印总价
    total = cart.calculate_total()
    print(f"\n购物车总价: {total:.2f} 元")

    # 5. 移除某个商品
    print("\n--- 移除商品 ---")
    cart.remove_item("笔记本")
    cart.remove_item("耳机") 

    # 6. 再次显示购物车和总价
    print("\n--- 移除后的购物车 ---")
    cart.display_cart()
    print(f"\n购物车总价: {cart.calculate_total():.2f} 元")

    # 7. 清空购物车
    print("\n--- 清空购物车 ---")
    cart.clear_cart()
    cart.display_cart()
