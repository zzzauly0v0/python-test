"""
LeetCode 1. 两数之和 (Two Sum)

题目描述:
给定一个整数数组 nums 和一个整数目标值 target,请你在该数组中找出和为目标值 target 的那两个整数,
并返回它们的数组下标。

你可以假设每种输入只会对应一个答案。但是,数组中同一个元素在答案里不能重复出现。
你可以按任意顺序返回答案。

示例 1:
输入:nums = [2,7,11,15], target = 9
输出:[0,1]
解释:因为 nums[0] + nums[1] == 9 ,返回 [0, 1] 。

示例 2:
输入:nums = [3,2,4], target = 6
输出:[1,2]

示例 3:
输入:nums = [3,3], target = 6
输出:[0,1]

提示:
- 2 &lt;= nums.length &lt;= 10^4
- -10^9 &lt;= nums[i] &lt;= 10^9
- -10^9 &lt;= target &lt;= 10^9
- 只会存在一个有效答案

解题思路:
1. 暴力法:双重循环,时间复杂度 O(n²),空间复杂度 O(1)
2. 哈希表法:一次遍历,用哈希表存储已访问的元素,时间复杂度 O(n),空间复杂度 O(n)
"""

def main():
    user_input = input("请输入用逗号分隔的数字:")
    target_num = int(input("请输入要寻找的数字:"))
    nums = [int(num) for num in user_input.split(",")]
    # 定义一个字典,用来存放能匹配的数
    my_dict = {}
    # nums进行拆分返回nums中的数值和下标
    for i, num in enumerate(nums):
        complement = target_num - num # 计算当前元素所需的配对数
        if complement in my_dict:
            print(f"输出:[{my_dict[complement]},{i}]")
            return 
        # 没有的话就把当前数和下标存入字典
        my_dict[num] = i
if __name__ == "__main__":
    main()