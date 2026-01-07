import unittest
import sys
import os

# 添加项目根目录到Python路径
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from algorithms.sorting.sorting import (
    bubble_sort,
    selection_sort,
    insertion_sort,
    quick_sort,
    merge_sort,
    shell_sort
)

class TestSortingAlgorithms(unittest.TestCase):
    """排序算法单元测试类"""
    
    def setUp(self):
        """测试前的准备工作"""
        # 测试用例数据
        self.unsorted_array = [64, 34, 25, 12, 22, 11, 90]
        self.sorted_array = [11, 12, 22, 25, 34, 64, 90]
        self.reverse_sorted_array = [90, 64, 34, 25, 22, 12, 11]
        self.duplicate_array = [34, 25, 64, 22, 34, 90, 11, 12, 25]
        self.single_element_array = [42]
        self.empty_array = []
    
    def test_bubble_sort(self):
        """测试冒泡排序算法"""
        # 测试正常情况
        self.assertEqual(bubble_sort(self.unsorted_array.copy()), self.sorted_array)
        # 测试已排序数组
        self.assertEqual(bubble_sort(self.sorted_array.copy()), self.sorted_array)
        # 测试逆序数组
        self.assertEqual(bubble_sort(self.reverse_sorted_array.copy()), self.sorted_array)
        # 测试包含重复元素的数组
        self.assertEqual(bubble_sort(self.duplicate_array.copy()), sorted(self.duplicate_array))
        # 测试单元素数组
        self.assertEqual(bubble_sort(self.single_element_array.copy()), self.single_element_array)
        # 测试空数组
        self.assertEqual(bubble_sort(self.empty_array.copy()), self.empty_array)
    
    def test_selection_sort(self):
        """测试选择排序算法"""
        # 测试正常情况
        self.assertEqual(selection_sort(self.unsorted_array.copy()), self.sorted_array)
        # 测试已排序数组
        self.assertEqual(selection_sort(self.sorted_array.copy()), self.sorted_array)
        # 测试逆序数组
        self.assertEqual(selection_sort(self.reverse_sorted_array.copy()), self.sorted_array)
        # 测试包含重复元素的数组
        self.assertEqual(selection_sort(self.duplicate_array.copy()), sorted(self.duplicate_array))
        # 测试单元素数组
        self.assertEqual(selection_sort(self.single_element_array.copy()), self.single_element_array)
        # 测试空数组
        self.assertEqual(selection_sort(self.empty_array.copy()), self.empty_array)
    
    def test_insertion_sort(self):
        """测试插入排序算法"""
        # 测试正常情况
        self.assertEqual(insertion_sort(self.unsorted_array.copy()), self.sorted_array)
        # 测试已排序数组
        self.assertEqual(insertion_sort(self.sorted_array.copy()), self.sorted_array)
        # 测试逆序数组
        self.assertEqual(insertion_sort(self.reverse_sorted_array.copy()), self.sorted_array)
        # 测试包含重复元素的数组
        self.assertEqual(insertion_sort(self.duplicate_array.copy()), sorted(self.duplicate_array))
        # 测试单元素数组
        self.assertEqual(insertion_sort(self.single_element_array.copy()), self.single_element_array)
        # 测试空数组
        self.assertEqual(insertion_sort(self.empty_array.copy()), self.empty_array)
    
    def test_quick_sort(self):
        """测试快速排序算法"""
        # 测试正常情况
        self.assertEqual(quick_sort(self.unsorted_array.copy()), self.sorted_array)
        # 测试已排序数组
        self.assertEqual(quick_sort(self.sorted_array.copy()), self.sorted_array)
        # 测试逆序数组
        self.assertEqual(quick_sort(self.reverse_sorted_array.copy()), self.sorted_array)
        # 测试包含重复元素的数组
        self.assertEqual(quick_sort(self.duplicate_array.copy()), sorted(self.duplicate_array))
        # 测试单元素数组
        self.assertEqual(quick_sort(self.single_element_array.copy()), self.single_element_array)
        # 测试空数组
        self.assertEqual(quick_sort(self.empty_array.copy()), self.empty_array)
    
    def test_merge_sort(self):
        """测试归并排序算法"""
        # 测试正常情况
        self.assertEqual(merge_sort(self.unsorted_array.copy()), self.sorted_array)
        # 测试已排序数组
        self.assertEqual(merge_sort(self.sorted_array.copy()), self.sorted_array)
        # 测试逆序数组
        self.assertEqual(merge_sort(self.reverse_sorted_array.copy()), self.sorted_array)
        # 测试包含重复元素的数组
        self.assertEqual(merge_sort(self.duplicate_array.copy()), sorted(self.duplicate_array))
        # 测试单元素数组
        self.assertEqual(merge_sort(self.single_element_array.copy()), self.single_element_array)
        # 测试空数组
        self.assertEqual(merge_sort(self.empty_array.copy()), self.empty_array)
    
    def test_shell_sort(self):
        """测试希尔排序算法"""
        # 测试正常情况
        self.assertEqual(shell_sort(self.unsorted_array.copy()), self.sorted_array)
        # 测试已排序数组
        self.assertEqual(shell_sort(self.sorted_array.copy()), self.sorted_array)
        # 测试逆序数组
        self.assertEqual(shell_sort(self.reverse_sorted_array.copy()), self.sorted_array)
        # 测试包含重复元素的数组
        self.assertEqual(shell_sort(self.duplicate_array.copy()), sorted(self.duplicate_array))
        # 测试单元素数组
        self.assertEqual(shell_sort(self.single_element_array.copy()), self.single_element_array)
        # 测试空数组
        self.assertEqual(shell_sort(self.empty_array.copy()), self.empty_array)

if __name__ == '__main__':
    unittest.main()
