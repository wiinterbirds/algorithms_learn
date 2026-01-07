import unittest
import sys
import os

# 添加项目根目录到Python路径
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from algorithms.searching.searching import (
    linear_search,
    binary_search,
    binary_search_recursive,
    interpolation_search,
    fibonacci_search
)

class TestSearchingAlgorithms(unittest.TestCase):
    """查找算法单元测试类"""
    
    def setUp(self):
        """测试前的准备工作"""
        # 测试用例数据（已排序数组）
        self.sorted_array = [11, 12, 22, 25, 34, 64, 90]
        self.duplicate_array = [11, 12, 22, 25, 34, 34, 64, 90]
        self.empty_array = []
    
    def test_linear_search(self):
        """测试线性查找算法"""
        # 测试正常情况
        self.assertEqual(linear_search(self.sorted_array, 25), 3)
        self.assertEqual(linear_search(self.sorted_array, 11), 0)
        self.assertEqual(linear_search(self.sorted_array, 90), 6)
        # 测试不存在的元素
        self.assertEqual(linear_search(self.sorted_array, 50), -1)
        self.assertEqual(linear_search(self.sorted_array, 100), -1)
        # 测试包含重复元素的数组
        self.assertEqual(linear_search(self.duplicate_array, 34), 4)  # 线性查找返回第一个匹配的索引
        # 测试空数组
        self.assertEqual(linear_search(self.empty_array, 25), -1)
    
    def test_binary_search(self):
        """测试二分查找算法（迭代版本）"""
        # 测试正常情况
        self.assertEqual(binary_search(self.sorted_array, 25), 3)
        self.assertEqual(binary_search(self.sorted_array, 11), 0)
        self.assertEqual(binary_search(self.sorted_array, 90), 6)
        # 测试不存在的元素
        self.assertEqual(binary_search(self.sorted_array, 50), -1)
        self.assertEqual(binary_search(self.sorted_array, 100), -1)
        # 测试包含重复元素的数组
        self.assertIn(binary_search(self.duplicate_array, 34), [4, 5])  # 二分查找可能返回任意一个匹配的索引
        # 测试空数组
        self.assertEqual(binary_search(self.empty_array, 25), -1)
    
    def test_binary_search_recursive(self):
        """测试二分查找算法（递归版本）"""
        # 测试正常情况
        self.assertEqual(binary_search_recursive(self.sorted_array, 25), 3)
        self.assertEqual(binary_search_recursive(self.sorted_array, 11), 0)
        self.assertEqual(binary_search_recursive(self.sorted_array, 90), 6)
        # 测试不存在的元素
        self.assertEqual(binary_search_recursive(self.sorted_array, 50), -1)
        self.assertEqual(binary_search_recursive(self.sorted_array, 100), -1)
        # 测试包含重复元素的数组
        self.assertIn(binary_search_recursive(self.duplicate_array, 34), [4, 5])  # 二分查找可能返回任意一个匹配的索引
        # 测试空数组
        self.assertEqual(binary_search_recursive(self.empty_array, 25), -1)
    
    def test_interpolation_search(self):
        """测试插值查找算法"""
        # 测试正常情况
        self.assertEqual(interpolation_search(self.sorted_array, 25), 3)
        self.assertEqual(interpolation_search(self.sorted_array, 11), 0)
        self.assertEqual(interpolation_search(self.sorted_array, 90), 6)
        # 测试不存在的元素
        self.assertEqual(interpolation_search(self.sorted_array, 50), -1)
        self.assertEqual(interpolation_search(self.sorted_array, 100), -1)
        # 测试包含重复元素的数组
        self.assertIn(interpolation_search(self.duplicate_array, 34), [4, 5])  # 插值查找可能返回任意一个匹配的索引
        # 测试空数组
        self.assertEqual(interpolation_search(self.empty_array, 25), -1)
    
    def test_fibonacci_search(self):
        """测试斐波那契查找算法"""
        # 测试正常情况
        self.assertEqual(fibonacci_search(self.sorted_array, 25), 3)
        self.assertEqual(fibonacci_search(self.sorted_array, 11), 0)
        self.assertEqual(fibonacci_search(self.sorted_array, 90), 6)
        # 测试不存在的元素
        self.assertEqual(fibonacci_search(self.sorted_array, 50), -1)
        self.assertEqual(fibonacci_search(self.sorted_array, 100), -1)
        # 测试包含重复元素的数组
        self.assertIn(fibonacci_search(self.duplicate_array, 34), [4, 5])  # 斐波那契查找可能返回任意一个匹配的索引
        # 测试空数组
        self.assertEqual(fibonacci_search(self.empty_array, 25), -1)

if __name__ == '__main__':
    unittest.main()
