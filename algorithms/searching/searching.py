"""查找算法模块

本模块实现了多种常用的查找算法，包括：
- 线性查找
- 二分查找
- 插值查找
- 斐波那契查找

每个算法都包含详细的注释，说明算法原理、时间复杂度和空间复杂度。
"""


def linear_search(arr, target):
    """
    线性查找算法
    
    原理：从数组的第一个元素开始，逐个比较元素与目标值，
    如果找到匹配的值，则返回该元素的索引；如果遍历完整个数组仍未找到，
    则返回-1表示未找到。
    
    时间复杂度：
        - 最好情况：O(1)（目标值在数组的第一个位置）
        - 平均情况：O(n)
        - 最坏情况：O(n)
    空间复杂度：O(1)
    
    参数：
        arr: 待查找的列表
        target: 要查找的目标值
    返回：
        目标值在列表中的索引，如果未找到则返回-1
    """
    for i in range(len(arr)):
        if arr[i] == target:
            return i
    return -1


def binary_search(arr, target):
    """
    二分查找算法
    
    原理：二分查找要求数组必须是有序的。算法首先找到数组的中间元素，
    如果中间元素等于目标值，则返回中间元素的索引；
    如果目标值小于中间元素，则在左半部分继续查找；
    如果目标值大于中间元素，则在右半部分继续查找。
    重复这个过程，直到找到目标值或确定目标值不存在。
    
    时间复杂度：
        - 最好情况：O(1)（目标值是中间元素）
        - 平均情况：O(log n)
        - 最坏情况：O(log n)
    空间复杂度：O(1)
    
    参数：
        arr: 待查找的有序列表（升序）
        target: 要查找的目标值
    返回：
        目标值在列表中的索引，如果未找到则返回-1
    """
    left = 0
    right = len(arr) - 1
    
    while left <= right:
        # 计算中间索引，避免整数溢出
        mid = left + (right - left) // 2
        
        # 目标值等于中间元素，返回索引
        if arr[mid] == target:
            return mid
        # 目标值小于中间元素，在左半部分查找
        elif arr[mid] > target:
            right = mid - 1
        # 目标值大于中间元素，在右半部分查找
        else:
            left = mid + 1
    
    # 未找到目标值
    return -1


def binary_search_recursive(arr, target):
    """
    二分查找算法（递归实现）
    
    原理：与迭代版本的二分查找相同，只是使用递归方式实现。
    
    时间复杂度：
        - 最好情况：O(1)
        - 平均情况：O(log n)
        - 最坏情况：O(log n)
    空间复杂度：O(log n)（递归调用栈的深度）
    
    参数：
        arr: 待查找的有序列表（升序）
        target: 要查找的目标值
    返回：
        目标值在列表中的索引，如果未找到则返回-1
    """
    def _binary_search(arr, target, left, right):
        if left > right:
            return -1
        
        mid = left + (right - left) // 2
        
        if arr[mid] == target:
            return mid
        elif arr[mid] > target:
            return _binary_search(arr, target, left, mid - 1)
        else:
            return _binary_search(arr, target, mid + 1, right)
    
    return _binary_search(arr, target, 0, len(arr) - 1)


def interpolation_search(arr, target):
    """
    插值查找算法
    
    原理：插值查找是二分查找的改进版本，它根据目标值在数组中的可能位置来选择中间点，
    而不是总是选择中间位置。插值查找假设数组元素均匀分布，对于均匀分布的数组，
    插值查找的性能优于二分查找。
    
    时间复杂度：
        - 最好情况：O(1)
        - 平均情况：O(log log n)
        - 最坏情况：O(n)
    空间复杂度：O(1)
    
    参数：
        arr: 待查找的有序列表（升序）
        target: 要查找的目标值
    返回：
        目标值在列表中的索引，如果未找到则返回-1
    """
    left = 0
    right = len(arr) - 1
    
    while left <= right and target >= arr[left] and target <= arr[right]:
        # 如果左右边界相同，直接比较
        if left == right:
            if arr[left] == target:
                return left
            return -1
        
        # 计算插值位置
        # pos = left + ((target - arr[left]) * (right - left)) // (arr[right] - arr[left])
        pos = left + (target - arr[left]) * (right - left) // (arr[right] - arr[left])
        
        # 防止pos超出数组范围
        if pos < left or pos > right:
            break
        
        # 目标值等于中间元素，返回索引
        if arr[pos] == target:
            return pos
        # 目标值小于中间元素，在左半部分查找
        elif arr[pos] > target:
            right = pos - 1
        # 目标值大于中间元素，在右半部分查找
        else:
            left = pos + 1
    
    # 未找到目标值
    return -1


def fibonacci_search(arr, target):
    """
    斐波那契查找算法
    
    原理：斐波那契查找是二分查找的另一种改进版本，它利用斐波那契数列来确定中间点。
    斐波那契查找的主要思想是将待查找数组的长度扩展到最接近的斐波那契数，
    然后利用斐波那契数列的性质来选择中间点。
    
    时间复杂度：
        - 最好情况：O(1)
        - 平均情况：O(log n)
        - 最坏情况：O(log n)
    空间复杂度：O(1)
    
    参数：
        arr: 待查找的有序列表（升序）
        target: 要查找的目标值
    返回：
        目标值在列表中的索引，如果未找到则返回-1
    """
    n = len(arr)
    
    # 生成斐波那契数列
    def _generate_fibonacci(n):
        fib = [0, 1]
        while fib[-1] < n:
            fib.append(fib[-1] + fib[-2])
        return fib
    
    # 获取斐波那契数列
    fib = _generate_fibonacci(n)
    k = len(fib) - 1
    
    # 扩展数组长度到最接近的斐波那契数
    while fib[k] > n:
        k -= 1
    
    # 确保k至少为1
    k = max(1, k)
    
    # 创建扩展后的数组，用原数组最后一个元素填充
    extended_arr = arr + [arr[-1]] * (fib[k] - n)
    
    left = 0
    right = n - 1
    
    while left <= right:
        # 确保k-1 >= 0
        fib_k_1 = fib[k - 1] if k - 1 >= 0 else 0
        # 计算中间索引
        mid = left + fib_k_1 - 1
        # 确保mid在extended_arr的范围内
        mid = min(mid, len(extended_arr) - 1)
        
        # 目标值等于中间元素，返回索引
        if extended_arr[mid] == target:
            # 如果索引超过原数组长度，返回原数组最后一个元素的索引
            if mid < n:
                return mid
            else:
                return n - 1
        # 目标值小于中间元素，在左半部分查找
        elif extended_arr[mid] > target:
            right = mid - 1
            k -= 1
        # 目标值大于中间元素，在右半部分查找
        else:
            left = mid + 1
            k -= 2
    
    # 未找到目标值
    return -1
