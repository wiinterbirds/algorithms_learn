"""动态规划算法示例

本示例展示了如何使用项目中实现的各种动态规划算法。
"""

import sys
import os
# 添加项目根目录到Python路径
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from algorithms.dynamic_programming.dynamic_programming import (
    fibonacci,
    fibonacci_optimized,
    longest_common_subsequence,
    longest_increasing_subsequence,
    lis_optimized,
    knapsack_01,
    knapsack_01_optimized,
    knapsack_unbounded,
    coin_change,
    climb_stairs,
    climb_stairs_optimized
)


def main():
    print("📊 动态规划算法示例")
    
    # 1. 斐波那契数列
    print("\n1. 斐波那契数列")
    n = 10
    print(f"Fibonacci({n}) = {fibonacci(n)}")
    print(f"Fibonacci（优化版）({n}) = {fibonacci_optimized(n)}")
    
    # 2. 最长公共子序列
    print("\n2. 最长公共子序列")
    s1 = "ABCBDAB"
    s2 = "BDCABA"
    lcs_length = longest_common_subsequence(s1, s2)
    print(f"字符串 '{s1}' 和 '{s2}' 的最长公共子序列长度: {lcs_length}")
    
    # 3. 最长递增子序列
    print("\n3. 最长递增子序列")
    arr = [10, 9, 2, 5, 3, 7, 101, 18]
    print(f"数组 {arr}")
    lis_length = longest_increasing_subsequence(arr)
    lis_optimized_length = lis_optimized(arr)
    print(f"最长递增子序列长度（O(n²)）: {lis_length}")
    print(f"最长递增子序列长度（O(n log n)）: {lis_optimized_length}")
    
    # 4. 0-1背包问题
    print("\n4. 0-1背包问题")
    weights = [1, 3, 4, 5]
    values = [1, 4, 5, 7]
    capacity = 7
    max_value_01 = knapsack_01(weights, values, capacity)
    max_value_01_optimized = knapsack_01_optimized(weights, values, capacity)
    print(f"物品重量: {weights}")
    print(f"物品价值: {values}")
    print(f"背包容量: {capacity}")
    print(f"0-1背包最大价值: {max_value_01}")
    print(f"0-1背包最大价值（优化版）: {max_value_01_optimized}")
    
    # 5. 完全背包问题
    print("\n5. 完全背包问题")
    max_value_unbounded = knapsack_unbounded(weights, values, capacity)
    print(f"完全背包最大价值: {max_value_unbounded}")
    
    # 6. 最少硬币找零问题
    print("\n6. 最少硬币找零问题")
    coins = [1, 2, 5]
    amount = 11
    min_coins = coin_change(coins, amount)
    print(f"硬币面额: {coins}")
    print(f"目标金额: {amount}")
    print(f"最少硬币数量: {min_coins}")
    
    # 7. 爬楼梯问题
    print("\n7. 爬楼梯问题")
    steps = 10
    ways = climb_stairs(steps)
    ways_optimized = climb_stairs_optimized(steps)
    print(f"楼梯阶数: {steps}")
    print(f"爬楼梯的方法数: {ways}")
    print(f"爬楼梯的方法数（优化版）: {ways_optimized}")


if __name__ == "__main__":
    main()
