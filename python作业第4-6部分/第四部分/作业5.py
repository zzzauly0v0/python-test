# ============================================================================
# 作业五：综合应用 - 购物车系统
# ============================================================================
#
# 任务描述：
# 编写一个购物车系统，实现以下功能：
# 1. 创建一个商品列表，每个商品是一个字典，包含：
#    - 商品名称、价格、库存数量
#    - 至少包含5个商品
# 2. 创建一个购物车（空列表），用于存储用户选择的商品
# 3. 显示菜单：
#    - 1. 查看所有商品
#    - 2. 添加商品到购物车
#    - 3. 查看购物车
#    - 4. 计算购物车总价
#    - 5. 清空购物车
#    - 6. 退出
# 4. 使用while循环让程序可以重复执行，直到用户选择退出
# 5. 实现各个菜单功能：
#    - 查看商品：遍历商品列表，显示所有商品信息
#    - 添加商品：提示用户输入商品名称和数量，检查库存，添加到购物车
#    - 查看购物车：显示购物车中的所有商品和数量
#    - 计算总价：遍历购物车，计算所有商品的总价
#    - 清空购物车：清空购物车列表

# 初始化购物车
products = [
    {"名称": "苹果",   "价格": 5.0,   "库存": 100},
    {"名称": "牛奶",   "价格": 12.5,  "库存": 50},
    {"名称": "面包",   "价格": 8.0,   "库存": 30},
    {"名称": "鸡蛋",   "价格": 15.0,  "库存": 200},
    {"名称": "矿泉水", "价格": 2.0,   "库存": 500},
]

shopping_cart = []

while True:
    # 显示菜单
    print("""
========== 购物车系统 ==========
  1. 查看所有商品
  2. 添加商品到购物车
  3. 查看购物车
  4. 计算购物车总价
  5. 清空购物车
  6. 退出
================================""")
    
    choice = input("请输入选项(1-6):")

    if choice == "1":
        print("\n---------- 所有商品 ----------")
        for idx, p in enumerate(products, 1):
            print(f"{idx}. {p['名称']:<6} 价格:{p['价格']:.2f}元  库存:{p['库存']}")
    
    elif choice == "2":
        buy_name = input("输入要购买的商品名称: ")

        found_product = None 
        for p in products:
            if p["名称"] == buy_name:
                found_product = p
                break
        
        if found_product is None:
            print(f"商品{buy_name}不存在")
        else :
            buy_count = int(input(f"输入购买数量（库存:{found_product['库存']}):"))
            
            # 检查库存是否充足
            if buy_count > found_product["库存"]:
                print(f"❌ 库存不足！最多可购买 {found_product['库存']} 件")
            else:
                in_cart = None
                for item in shopping_cart:
                    if item["名称"] == buy_name:
                        in_cart = item
                        break
            
                if in_cart:
                    in_cart["数量"] += buy_count          # 已有则累加数量
                else:
                    shopping_cart.append({                 # 没有则新增一条
                        "名称": found_product["名称"],
                        "价格": found_product["价格"],
                        "数量": buy_count
                    })
                found_product["库存"] -= buy_count # 扣减
                print(f"已添加 {buy_name} × {buy_count}到购物车")
    # 查看购物车
    elif choice == "3":
        if len(shopping_cart) == 0:
            print("购物车是空的！")
        else:
            print("\n---------- 购物车 ----------")
            for idx, item in enumerate(shopping_cart, 1):
                subtotal = item["价格"] * item["数量"]
                print(f"{idx}. {item['名称']:<6} 单价:{item['价格']:.2f}  数量:{item['数量']}  小计:{subtotal:.2f}元")

    # 计算总价
    elif choice == "4":
        if len(shopping_cart) == 0:
            print("购物车是空的, 无法计算总价!")
        else:
            total = 0
            for item in shopping_cart:
                total += item["价格"] * item["数量"]
            print(f"\n 购物车总价:{total:.2f}")
    # 清空购物测
    elif choice == "5":
        shopping_cart.clear()
        print("购物车已清空!")
    # 退出
    elif choice == "6":
        print("感谢使用")
        break
    else:
        print("无效选项")