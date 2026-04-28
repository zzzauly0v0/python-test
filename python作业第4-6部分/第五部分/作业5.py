# ============================================================================
# 作业五：综合应用 - 计算器程序（函数版）
# ============================================================================
#
# 任务描述：
# 将之前的购物车系统改造成使用函数的版本，定义以下函数：
# 1. display_menu()：显示菜单
# 2. show_products(products)：显示所有商品
# 3. add_to_cart(cart, products, product_name, quantity)：添加商品到购物车
# 4. show_cart(cart)：显示购物车内容
# 5. calculate_total(cart)：计算购物车总价
# 6. clear_cart(cart)：清空购物车
# 7. main()：主函数，包含主循环和菜单逻辑
#
# 在主程序中：
# - 调用main()函数启动程序
# - 使用函数组织代码，使程序更模块化
#
# 要求：
# - 使用函数重构代码
# - 每个功能对应一个函数
# - 使用main()函数作为程序入口
# - 代码结构清晰，易于维护
# - 添加详细的注释

# ============================================================================
# 作业五：综合应用 - 购物车系统（函数版）
# ============================================================================

def display_menu() -> None:
    """显示主菜单"""
    print("""
========== 购物车系统 ==========
  1. 查看所有商品
  2. 添加商品到购物车
  3. 查看购物车
  4. 计算购物车总价
  5. 清空购物车
  0. 退出
================================""")


def show_products(products: list) -> None:
    """显示所有商品信息"""
    print("\n---------- 所有商品 ----------")
    for idx, p in enumerate(products, 1):
        print(f"{idx}. {p['名称']:<6} 价格:{p['价格']:.2f}元  库存:{p['库存']}")


def add_to_cart(cart: list, products: list, product_name: str, quantity: int) -> None:
    """
    添加商品到购物车
    - 商品名和数量由 main() 负责收集，函数只负责处理数据
    - 这样函数职责单一，也方便以后自动化测试
    """
    # 在商品库中查找
    found_product = None
    for p in products:
        if p["名称"] == product_name:
            found_product = p
            break

    if found_product is None:
        print(f"商品 {product_name} 不存在")
        return  # 提前返回，下面的代码不再执行

    if quantity > found_product["库存"]:
        print(f"❌ 库存不足！最多可购买 {found_product['库存']} 件")
        return

    # 检查购物车里是否已有该商品
    in_cart = None
    for item in cart:
        if item["名称"] == product_name:
            in_cart = item
            break

    if in_cart:
        in_cart["数量"] += quantity
    else:
        cart.append({
            "名称": found_product["名称"],
            "价格": found_product["价格"],
            "数量": quantity
        })

    found_product["库存"] -= quantity
    print(f"✅ 已添加 {product_name} × {quantity} 到购物车")


def show_cart(cart: list) -> None:
    """显示购物车内容"""
    if not cart:
        print("购物车是空的！")
        return

    print("\n---------- 购物车 ----------")
    for idx, item in enumerate(cart, 1):
        subtotal = item["价格"] * item["数量"]
        print(f"{idx}. {item['名称']:<6} 单价:{item['价格']:.2f}  数量:{item['数量']}  小计:{subtotal:.2f}元")


def calculate_total(cart: list) -> float:
    """
    计算购物车总价并返回
    - 返回 float 而不是直接 print，调用者可以决定怎么用这个值
    """
    if not cart:
        print("购物车是空的，无法计算总价！")
        return 0.0

    total = sum(item["价格"] * item["数量"] for item in cart)
    print(f"\n购物车总价：{total:.2f} 元")
    return total


def clear_cart(cart: list) -> None:
    """清空购物车"""
    cart.clear()
    print("购物车已清空！")


def main() -> None:
    """主函数：初始化数据，运行主循环"""
    products = [
        {"名称": "苹果",   "价格": 5.0,  "库存": 100},
        {"名称": "牛奶",   "价格": 12.5, "库存": 50},
        {"名称": "面包",   "价格": 8.0,  "库存": 30},
        {"名称": "鸡蛋",   "价格": 15.0, "库存": 200},
        {"名称": "矿泉水", "价格": 2.0,  "库存": 500},
    ]
    cart = []

    while True:
        display_menu()
        choice = input("请输入选项：").strip()

        if choice == "1":
            show_products(products)

        elif choice == "2":
            # input() 在 main() 里收集，处理逻辑交给函数
            product_name = input("输入要购买的商品名称：").strip()
            show_products(products)
            quantity = int(input("输入购买数量：").strip())
            add_to_cart(cart, products, product_name, quantity)

        elif choice == "3":
            show_cart(cart)

        elif choice == "4":
            calculate_total(cart)

        elif choice == "5":
            clear_cart(cart)

        elif choice == "0":
            print("感谢使用，再见！")
            break

        else:
            print("无效选项，请重新输入")


# ── 程序入口 ─────────────────────────────────────────────
if __name__ == "__main__":
    main()