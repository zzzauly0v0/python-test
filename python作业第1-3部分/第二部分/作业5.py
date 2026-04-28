# ============================================================================
# 作业五：综合应用 - 购物计算器
# ============================================================================
#
# 任务描述：
# 编写一个购物计算器程序，实现以下功能：
# 1. 提示用户输入以下信息：
#    - 商品1名称、单价、数量
#    - 商品2名称、单价、数量
#    - 商品3名称、单价、数量
# 2. 计算每个商品的小计（单价 × 数量）
# 3. 计算所有商品的总价（三个小计相加）
# 4. 假设折扣率为0.9（打9折），计算折扣后的价格
# 5. 输出格式化的购物清单，包括：
#    - 每个商品的名称、单价、数量、小计
#    - 总价（折扣前）
#    - 折扣率
#    - 折扣后价格
#
# 要求：
# - 使用有意义的变量名
# - 添加详细的注释
# - 输出格式要清晰，可以使用分隔线
# - 价格保留两位小数
# - 使用格式化字符串输出
# 主程序
if __name__ == "__main__":
    # 添加标题
    print("=" * 50)
    print("\t购物计算器")
    print("=" * 50)
    
    # 下面是用户输入部分
    print("\n请输入商品信息：")
    
    # 商品1信息
    item1_name = input("\n商品1名称: ")
    item1_price = float(input("商品1单价 (元): "))
    item1_quantity = int(input("商品1数量: "))
    
    # 商品2信息
    item2_name = input("\n商品2名称: ")
    item2_price = float(input("商品2单价 (元): "))
    item2_quantity = int(input("商品2数量: "))
    
    # 商品3信息
    item3_name = input("\n商品3名称: ")
    item3_price = float(input("商品3单价 (元): "))
    item3_quantity = int(input("商品3数量: "))
    
    # 计算小计
    item1_subtotal = item1_price * item1_quantity
    item2_subtotal = item2_price * item2_quantity
    item3_subtotal = item3_price * item3_quantity
    
    # 计算总价
    total_price = item1_subtotal + item2_subtotal + item3_subtotal
    
    # 折扣率和折扣后价格
    discount_rate = 0.9
    discounted_price = total_price * discount_rate
    
    # 输出购物清单
    print("\n" + "=" * 50)
    print("购物清单")
    print("=" * 50)
    
    # 输出商品详情
    print(f"\n商品名称\t单价\t数量\t小计")
    print("-" * 50)
    print(f"{item1_name}\t{item1_price:.2f}\t{item1_quantity}\t{item1_subtotal:.2f}")
    print(f"{item2_name}\t{item2_price:.2f}\t{item2_quantity}\t{item2_subtotal:.2f}")
    print(f"{item3_name}\t{item3_price:.2f}\t{item3_quantity}\t{item3_subtotal:.2f}")
    
    # 输出总价和折扣信息
    print("-" * 50)
    print(f"总价：{total_price:.2f} 元")
    print(f"折扣率：{discount_rate * 100:.0f}% (打折)")
    print(f"折扣后价格：{discounted_price:.2f} 元")
    print("=" * 50)
    
    # 结束信息
    print("\n购物计算完成！")

