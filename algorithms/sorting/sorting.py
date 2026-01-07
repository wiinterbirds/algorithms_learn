"""排序算法模块

本模块实现了多种常用的排序算法，包括：
- 冒泡排序
- 选择排序
- 插入排序
- 快速排序
- 归并排序
- 希尔排序

每个算法都包含详细的注释，说明算法原理、时间复杂度和空间复杂度。
"""


def bubble_sort(arr):
    """
    冒泡排序算法
    
    原理：重复地遍历要排序的数列，一次比较两个元素，如果它们的顺序错误就把它们交换过来。
    遍历数列的工作是重复地进行直到没有再需要交换的元素为止，也就是说该数列已经排序完成。
    
    时间复杂度：
        - 最好情况：O(n)（已排序数组）
        - 平均情况：O(n²)
        - 最坏情况：O(n²)
    空间复杂度：O(1)
    
    参数：
        arr: 待排序的列表
    返回：
        排序后的列表
    """
    n = len(arr)
    for i in range(n):
        # 标记是否发生交换
        swapped = False
        # 每轮循环后，最大的元素会移到末尾，所以下一轮循环的范围可以减少
        for j in range(0, n - i - 1):
            # 如果当前元素大于下一个元素，则交换它们
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
                swapped = True
        # 如果这一轮没有发生交换，说明数组已经排序完成，可以提前退出
        if not swapped:
            break
    return arr


def selection_sort(arr):
    """
    选择排序算法
    
    原理：每次从待排序的数据元素中选出最小（或最大）的一个元素，
    存放在序列的起始位置，直到全部待排序的数据元素排完。
    
    时间复杂度：
        - 最好情况：O(n²)
        - 平均情况：O(n²)
        - 最坏情况：O(n²)
    空间复杂度：O(1)
    
    参数：
        arr: 待排序的列表
    返回：
        排序后的列表
    """
    n = len(arr)
    for i in range(n):
        # 假设当前索引是最小元素的索引
        min_idx = i
        # 在未排序部分中找到最小元素的索引
        for j in range(i + 1, n):
            if arr[j] < arr[min_idx]:
                min_idx = j
        # 将找到的最小元素与当前位置元素交换
        arr[i], arr[min_idx] = arr[min_idx], arr[i]
    return arr


def insertion_sort(arr):
    """
    插入排序算法
    
    原理：将待排序的元素逐个插入到已排序的序列中的适当位置，
    直到所有元素都插入完毕，得到一个有序序列。
    
    时间复杂度：
        - 最好情况：O(n)（已排序数组）
        - 平均情况：O(n²)
        - 最坏情况：O(n²)
    空间复杂度：O(1)
    
    参数：
        arr: 待排序的列表
    返回：
        排序后的列表
    """
    n = len(arr)
    # 从第二个元素开始，逐个将元素插入到已排序部分
    for i in range(1, n):
        key = arr[i]
        # 从已排序部分的最后一个元素开始比较
        j = i - 1
        # 将大于key的元素向右移动
        while j >= 0 and key < arr[j]:
            arr[j + 1] = arr[j]
            j -= 1
        # 插入key到正确位置
        arr[j + 1] = key
    return arr


def quick_sort(arr):
    """
    快速排序算法
    
    原理：选择一个基准元素，通过一趟排序将待排序的数据分割成独立的两部分，
    其中一部分的所有元素都比基准元素小，另一部分的所有元素都比基准元素大，
    然后再按此方法对这两部分数据分别进行快速排序，整个排序过程可以递归进行，
    以此达到整个数据变成有序序列。
    
    时间复杂度：
        - 最好情况：O(n log n)（每次都能均匀分割数组）
        - 平均情况：O(n log n)
        - 最坏情况：O(n²)（数组已经有序或逆序）
    空间复杂度：
        - 最好情况：O(log n)
        - 最坏情况：O(n)
    
    参数：
        arr: 待排序的列表
    返回：
        排序后的列表
    """
    # 定义递归函数
    def _quick_sort(arr, low, high):
        if low < high:
            # 获取分区点
            pivot_index = _partition(arr, low, high)
            # 递归排序左半部分
            _quick_sort(arr, low, pivot_index - 1)
            # 递归排序右半部分
            _quick_sort(arr, pivot_index + 1, high)
        return arr
    
    # 定义分区函数
    def _partition(arr, low, high):
        # 选择最后一个元素作为基准
        pivot = arr[high]
        # 指向小于基准的元素的最后一个位置
        i = low - 1
        
        for j in range(low, high):
            # 如果当前元素小于等于基准，则将其与i+1位置的元素交换
            if arr[j] <= pivot:
                i += 1
                arr[i], arr[j] = arr[j], arr[i]
        
        # 将基准元素放到正确的位置
        arr[i + 1], arr[high] = arr[high], arr[i + 1]
        return i + 1
    
    return _quick_sort(arr, 0, len(arr) - 1)


def merge_sort(arr):
    """
    归并排序算法
    
    原理：将数组分成两个子数组，对每个子数组进行排序，然后将排序好的子数组合并成一个有序数组。
    递归地进行这个过程，直到子数组只有一个元素为止。
    
    时间复杂度：
        - 最好情况：O(n log n)
        - 平均情况：O(n log n)
        - 最坏情况：O(n log n)
    空间复杂度：O(n)（需要额外的空间来存储临时数组）
    
    参数：
        arr: 待排序的列表
    返回：
        排序后的列表
    """
    # 如果数组长度小于等于1，则已经有序
    if len(arr) <= 1:
        return arr
    
    # 找到数组的中间位置
    mid = len(arr) // 2
    
    # 递归地对左半部分和右半部分进行排序
    left_half = merge_sort(arr[:mid])
    right_half = merge_sort(arr[mid:])
    
    # 合并两个排序好的子数组
    return _merge(left_half, right_half)


def _merge(left, right):
    """
    合并两个有序数组
    
    参数：
        left: 左有序数组
        right: 右有序数组
    返回：
        合并后的有序数组
    """
    result = []
    i = j = 0
    
    # 比较两个数组的元素，将较小的元素加入结果数组
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1
    
    # 将左数组中剩余的元素加入结果数组
    result.extend(left[i:])
    # 将右数组中剩余的元素加入结果数组
    result.extend(right[j:])
    
    return result


def shell_sort(arr):
    """
    希尔排序算法
    
    原理：希尔排序是插入排序的改进版，它通过比较相距一定间隔的元素来工作，
    逐步减小间隔，直到比较相邻元素的最后一趟排序为止。
    
    时间复杂度：
        - 最好情况：O(n log n)
        - 平均情况：O(n^(3/2))
        - 最坏情况：O(n²)
    空间复杂度：O(1)
    
    参数：
        arr: 待排序的列表
    返回：
        排序后的列表
    """
    n = len(arr)
    # 初始间隔设为数组长度的一半
    gap = n // 2
    
    # 当间隔大于0时，继续排序
    while gap > 0:
        # 对每个子数组进行插入排序
        for i in range(gap, n):
            temp = arr[i]
            j = i
            # 将当前元素插入到正确的位置
            while j >= gap and arr[j - gap] > temp:
                arr[j] = arr[j - gap]
                j -= gap
            arr[j] = temp
        # 缩小间隔
        gap //= 2
    
    return arr
