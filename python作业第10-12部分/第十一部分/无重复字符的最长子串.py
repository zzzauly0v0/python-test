"""
LeetCode 3. 无重复字符的最长子串 (Longest Substring Without Repeating Characters)

题目描述:
给定一个字符串 s ,请你找出其中不含有重复字符的最长子串的长度。

示例 1:
输入: s = "abcabcbb"
输出: 3
解释: 因为无重复字符的最长子串是 "abc",所以其长度为 3。

示例 2:
输入: s = "bbbbb"
输出: 1
解释: 因为无重复字符的最长子串是 "b",所以其长度为 1。

示例 3:
输入: s = "pwwkew"
输出: 3
解释: 因为无重复字符的最长子串是 "wke",所以其长度为 3。
     请注意,你的答案必须是子串的长度,"pwke" 是一个子序列,不是子串。

提示:
- 0 &lt;= s.length &lt;= 5 * 10^4
- s 由英文字母、数字、符号和空格组成

解题思路:
滑动窗口法:
1. 使用两个指针 left 和 right 表示窗口的左右边界
2. 使用哈希表（字典）记录字符最后出现的位置
3. 当遇到重复字符时,移动左指针到重复字符的下一位
4. 不断更新最大长度
时间复杂度:O(n)
空间复杂度:O(min(m, n)),m是字符集大小
"""

def main():
    ss = input("请输入字符串：")
    
    if not ss:
        print(0)
        return

    my_dict = {}   # 记录字符最后出现的下标
    left = 0       # 窗口左边界
    max_num = 0    # 最大长度

    for right, char in enumerate(ss):
        # 若字符已在窗口内出现过，左指针跳到该字符上次位置的下一位
        if char in my_dict and my_dict[char] >= left:
            left = my_dict[char] + 1
        
        # 更新字符最后出现的位置
        my_dict[char] = right
        
        # 更新最大窗口长度（当前窗口大小 = right - left + 1）
        max_num = max(max_num, right - left + 1)

    print(f"最长无重复子串长度：{max_num}")

if __name__ == "__main__":
    main()