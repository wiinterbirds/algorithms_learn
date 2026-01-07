"""查找算法示例

本示例展示了如何使用项目中实现的各种查找算法。
"""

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


def main():
    # 示例数组（已排序）
    arr = [11, 12, 22, 25, 34, 64, 90]
    print(f"搜索数组: {arr}")
    
    # 要查找的目标值
    targets = [25, 100, 11, 90]
    
    for target in targets:
        print(f"\n🔍 查找目标值: {target}")
        
        # 线性查找
        linear_result = linear_search(arr, target)
        print(f"线性查找: {linear_result if linear_result != -1 else '未找到'}")
        
        # 二分查找（迭代版本）
        binary_result = binary_search(arr, target)
        print(f"二分查找（迭代）: {binary_result if binary_result != -1 else '未找到'}")
        
        # 二分查找（递归版本）
        binary_recursive_result = binary_search_recursive(arr, target)
        print(f"二分查找（递归）: {binary_recursive_result if binary_recursive_result != -1 else '未找到'}")
        
        # 插值查找
        interpolation_result = interpolation_search(arr, target)
        print(f"插值查找: {interpolation_result if interpolation_result != -1 else '未找到'}")
        
        # 斐波那契查找
        fibonacci_result = fibonacci_search(arr, target)
        print(f"斐波那契查找: {fibonacci_result if fibonacci_result != -1 else '未找到'}")


if __name__ == "__main__":
    main()
