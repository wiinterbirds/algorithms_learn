import unittest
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

class TestDynamicProgrammingAlgorithms(unittest.TestCase):
    """动态规划算法单元测试类"""
    
    def test_fibonacci(self):
        """测试斐波那契数列（基本版本）"""
        self.assertEqual(fibonacci(0), 0)
        self.assertEqual(fibonacci(1), 1)
        self.assertEqual(fibonacci(2), 1)
        self.assertEqual(fibonacci(3), 2)
        self.assertEqual(fibonacci(5), 5)
        self.assertEqual(fibonacci(10), 55)
        self.assertEqual(fibonacci(20), 6765)
    
    def test_fibonacci_optimized(self):
        """测试斐波那契数列（空间优化版本）"""
        self.assertEqual(fibonacci_optimized(0), 0)
        self.assertEqual(fibonacci_optimized(1), 1)
        self.assertEqual(fibonacci_optimized(2), 1)
        self.assertEqual(fibonacci_optimized(3), 2)
        self.assertEqual(fibonacci_optimized(5), 5)
        self.assertEqual(fibonacci_optimized(10), 55)
        self.assertEqual(fibonacci_optimized(20), 6765)
    
    def test_longest_common_subsequence(self):
        """测试最长公共子序列"""
        # 测试正常情况
        self.assertEqual(longest_common_subsequence("ABCBDAB", "BDCABA"), 4)
        self.assertEqual(longest_common_subsequence("AGGTAB", "GXTXAYB"), 4)
        self.assertEqual(longest_common_subsequence("ABC", "AC"), 2)
        # 测试空字符串
        self.assertEqual(longest_common_subsequence("", "ABC"), 0)
        self.assertEqual(longest_common_subsequence("ABC", ""), 0)
        self.assertEqual(longest_common_subsequence("", ""), 0)
        # 测试没有公共子序列的情况
        self.assertEqual(longest_common_subsequence("ABC", "DEF"), 0)
        # 测试完全相同的字符串
        self.assertEqual(longest_common_subsequence("ABCDEF", "ABCDEF"), 6)
    
    def test_longest_increasing_subsequence(self):
        """测试最长递增子序列（O(n²)版本）"""
        # 测试正常情况
        self.assertEqual(longest_increasing_subsequence([10, 9, 2, 5, 3, 7, 101, 18]), 4)
        self.assertEqual(longest_increasing_subsequence([0, 1, 0, 3, 2, 3]), 4)
        self.assertEqual(longest_increasing_subsequence([7, 7, 7, 7, 7, 7, 7]), 1)
        # 测试单元素数组
        self.assertEqual(longest_increasing_subsequence([5]), 1)
        # 测试空数组
        self.assertEqual(longest_increasing_subsequence([]), 0)
    
    def test_lis_optimized(self):
        """测试最长递增子序列（O(n log n)版本）"""
        # 测试正常情况
        self.assertEqual(lis_optimized([10, 9, 2, 5, 3, 7, 101, 18]), 4)
        self.assertEqual(lis_optimized([0, 1, 0, 3, 2, 3]), 4)
        self.assertEqual(lis_optimized([7, 7, 7, 7, 7, 7, 7]), 1)
        # 测试单元素数组
        self.assertEqual(lis_optimized([5]), 1)
        # 测试空数组
        self.assertEqual(lis_optimized([]), 0)
    
    def test_knapsack_01(self):
        """测试0-1背包问题（基本版本）"""
        weights = [1, 3, 4, 5]
        values = [1, 4, 5, 7]
        capacity = 7
        self.assertEqual(knapsack_01(weights, values, capacity), 9)  # 选择重量3和4的物品，总价值4+5=9
        
        weights = [2, 3, 4, 5]
        values = [3, 4, 5, 6]
        capacity = 8
        self.assertEqual(knapsack_01(weights, values, capacity), 10)  # 选择重量3和5的物品，总价值4+6=10
        
        # 测试容量为0的情况
        self.assertEqual(knapsack_01(weights, values, 0), 0)
        # 测试没有物品的情况
        self.assertEqual(knapsack_01([], [], capacity), 0)
    
    def test_knapsack_01_optimized(self):
        """测试0-1背包问题（空间优化版本）"""
        weights = [1, 3, 4, 5]
        values = [1, 4, 5, 7]
        capacity = 7
        self.assertEqual(knapsack_01_optimized(weights, values, capacity), 9)  # 选择重量3和4的物品，总价值4+5=9
        
        weights = [2, 3, 4, 5]
        values = [3, 4, 5, 6]
        capacity = 8
        self.assertEqual(knapsack_01_optimized(weights, values, capacity), 10)  # 选择重量3和5的物品，总价值4+6=10
        
        # 测试容量为0的情况
        self.assertEqual(knapsack_01_optimized(weights, values, 0), 0)
        # 测试没有物品的情况
        self.assertEqual(knapsack_01_optimized([], [], capacity), 0)
    
    def test_knapsack_unbounded(self):
        """测试完全背包问题"""
        weights = [1, 3, 4, 5]
        values = [1, 4, 5, 7]
        capacity = 7
        self.assertEqual(knapsack_unbounded(weights, values, capacity), 9)  # 选择两个重量3的物品和一个重量1的物品，总价值4+4+1=9
        
        weights = [2, 3, 4, 5]
        values = [3, 4, 5, 6]
        capacity = 8
        self.assertEqual(knapsack_unbounded(weights, values, capacity), 12)  # 选择4个重量2的物品，总价值3*4=12
        
        # 测试容量为0的情况
        self.assertEqual(knapsack_unbounded(weights, values, 0), 0)
        # 测试没有物品的情况
        self.assertEqual(knapsack_unbounded([], [], capacity), 0)
    
    def test_coin_change(self):
        """测试最少硬币找零问题"""
        # 测试正常情况
        coins = [1, 2, 5]
        amount = 11
        self.assertEqual(coin_change(coins, amount), 3)  # 5+5+1=11
        
        coins = [2]
        amount = 3
        self.assertEqual(coin_change(coins, amount), -1)  # 无法组成
        
        coins = [1]
        amount = 0
        self.assertEqual(coin_change(coins, amount), 0)  # 0元需要0个硬币
        
        coins = [1, 3, 4, 5]
        amount = 7
        self.assertEqual(coin_change(coins, amount), 2)  # 3+4=7 或 4+3=7
    
    def test_climb_stairs(self):
        """测试爬楼梯问题（基本版本）"""
        self.assertEqual(climb_stairs(0), 1)  # 0阶台阶有一种方法
        self.assertEqual(climb_stairs(1), 1)  # 1阶台阶有一种方法
        self.assertEqual(climb_stairs(2), 2)  # 2阶台阶有两种方法
        self.assertEqual(climb_stairs(3), 3)  # 3阶台阶有三种方法
        self.assertEqual(climb_stairs(5), 8)  # 5阶台阶有八种方法
        self.assertEqual(climb_stairs(10), 89)  # 10阶台阶有89种方法
    
    def test_climb_stairs_optimized(self):
        """测试爬楼梯问题（空间优化版本）"""
        self.assertEqual(climb_stairs_optimized(0), 1)  # 0阶台阶有一种方法
        self.assertEqual(climb_stairs_optimized(1), 1)  # 1阶台阶有一种方法
        self.assertEqual(climb_stairs_optimized(2), 2)  # 2阶台阶有两种方法
        self.assertEqual(climb_stairs_optimized(3), 3)  # 3阶台阶有三种方法
        self.assertEqual(climb_stairs_optimized(5), 8)  # 5阶台阶有八种方法
        self.assertEqual(climb_stairs_optimized(10), 89)  # 10阶台阶有89种方法

if __name__ == '__main__':
    unittest.main()
