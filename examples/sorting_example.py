"""排序算法示例

本示例展示了如何使用项目中实现的各种排序算法。
"""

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


def main():
    # 示例数组
    arr = [64, 34, 25, 12, 22, 11, 90]
    print(f"原始数组: {arr}")
    
    # 冒泡排序
    bubble_sorted = bubble_sort(arr.copy())
    print(f"冒泡排序: {bubble_sorted}")
    
    # 选择排序
    selection_sorted = selection_sort(arr.copy())
    print(f"选择排序: {selection_sorted}")
    
    # 插入排序
    insertion_sorted = insertion_sort(arr.copy())
    print(f"插入排序: {insertion_sorted}")
    
    # 快速排序
    quick_sorted = quick_sort(arr.copy())
    print(f"快速排序: {quick_sorted}")
    
    # 归并排序
    merge_sorted = merge_sort(arr.copy())
    print(f"归并排序: {merge_sorted}")
    
    # 希尔排序
    shell_sorted = shell_sort(arr.copy())
    print(f"希尔排序: {shell_sorted}")
    
    # 验证所有排序结果是否一致
    all_sorted = [bubble_sorted, selection_sorted, insertion_sorted, 
                  quick_sorted, merge_sorted, shell_sorted]
    if all(sorted_arr == all_sorted[0] for sorted_arr in all_sorted):
        print("\n✅ 所有排序算法结果一致！")
    else:
        print("\n❌ 排序算法结果不一致！")


if __name__ == "__main__":
    main()
