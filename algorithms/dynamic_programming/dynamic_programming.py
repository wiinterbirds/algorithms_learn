"""动态规划算法模块

本模块实现了多种常用的动态规划算法，包括：
- 斐波那契数列
- 最长公共子序列
- 最长递增子序列
- 0-1背包问题
- 完全背包问题
- 最少硬币找零问题
- 爬楼梯问题

每个算法都包含详细的注释，说明算法原理、时间复杂度和空间复杂度。
"""


def fibonacci(n):
    """
    斐波那契数列（动态规划实现）
    
    原理：斐波那契数列的定义是 F(0) = 0, F(1) = 1, F(n) = F(n-1) + F(n-2)（n >= 2）。
    动态规划实现通过存储已计算的结果，避免重复计算，提高效率。
    
    时间复杂度：O(n)
    空间复杂度：O(n)
    
    参数：
        n: 要计算的斐波那契数的位置
    返回：
        第n个斐波那契数
    """
    if n <= 0:
        return 0
    if n == 1:
        return 1
    
    # 创建dp数组存储中间结果
    dp = [0] * (n + 1)
    dp[0] = 0
    dp[1] = 1
    
    # 填充dp数组
    for i in range(2, n + 1):
        dp[i] = dp[i - 1] + dp[i - 2]
    
    return dp[n]


def fibonacci_optimized(n):
    """
    斐波那契数列（空间优化的动态规划实现）
    
    原理：由于计算第n个斐波那契数只需要前两个数的结果，
    因此可以只使用两个变量来存储中间结果，不需要整个dp数组。
    
    时间复杂度：O(n)
    空间复杂度：O(1)
    
    参数：
        n: 要计算的斐波那契数的位置
    返回：
        第n个斐波那契数
    """
    if n <= 0:
        return 0
    if n == 1:
        return 1
    
    a, b = 0, 1
    for _ in range(2, n + 1):
        a, b = b, a + b
    
    return b


def longest_common_subsequence(s1, s2):
    """
    最长公共子序列（LCS）
    
    原理：最长公共子序列是两个序列中都存在的最长的子序列，子序列不需要连续。
    使用动态规划的思想，创建一个二维数组dp[i][j]表示s1的前i个字符和s2的前j个字符的LCS长度。
    
    时间复杂度：O(m * n)，其中m和n分别是s1和s2的长度
    空间复杂度：O(m * n)
    
    参数：
        s1: 第一个字符串
        s2: 第二个字符串
    返回：
        最长公共子序列的长度
    """
    m, n = len(s1), len(s2)
    
    # 创建dp数组，dp[i][j]表示s1的前i个字符和s2的前j个字符的LCS长度
    dp = [[0] * (n + 1) for _ in range(m + 1)]
    
    # 填充dp数组
    for i in range(1, m + 1):
        for j in range(1, n + 1):
            if s1[i - 1] == s2[j - 1]:
                # 如果当前字符相同，则LCS长度加1
                dp[i][j] = dp[i - 1][j - 1] + 1
            else:
                # 如果当前字符不同，则取max(dp[i-1][j], dp[i][j-1])
                dp[i][j] = max(dp[i - 1][j], dp[i][j - 1])
    
    return dp[m][n]


def longest_increasing_subsequence(arr):
    """
    最长递增子序列（LIS）
    
    原理：最长递增子序列是数组中最长的严格递增子序列。
    使用动态规划的思想，创建一个一维数组dp[i]表示以arr[i]结尾的最长递增子序列的长度。
    
    时间复杂度：O(n²)
    空间复杂度：O(n)
    
    参数：
        arr: 输入数组
    返回：
        最长递增子序列的长度
    """
    if not arr:
        return 0
    
    n = len(arr)
    # dp[i]表示以arr[i]结尾的最长递增子序列的长度
    dp = [1] * n
    
    for i in range(1, n):
        for j in range(i):
            if arr[i] > arr[j]:
                dp[i] = max(dp[i], dp[j] + 1)
    
    return max(dp)


def lis_optimized(arr):
    """
    最长递增子序列（优化版，使用二分查找）
    
    原理：维护一个tails数组，其中tails[i]表示长度为i+1的所有递增子序列的最小末尾元素。
    遍历数组，对于每个元素，如果它大于tails的最后一个元素，则添加到tails末尾；
    否则，使用二分查找找到第一个大于等于它的元素，并替换它。
    
    时间复杂度：O(n log n)
    空间复杂度：O(n)
    
    参数：
        arr: 输入数组
    返回：
        最长递增子序列的长度
    """
    if not arr:
        return 0
    
    tails = []
    for num in arr:
        # 使用二分查找找到插入位置
        left, right = 0, len(tails) - 1
        while left <= right:
            mid = left + (right - left) // 2
            if tails[mid] < num:
                left = mid + 1
            else:
                right = mid - 1
        
        # 如果找到位置等于tails长度，说明num大于所有元素，添加到末尾
        if left == len(tails):
            tails.append(num)
        # 否则，替换第一个大于等于num的元素
        else:
            tails[left] = num
    
    return len(tails)


def knapsack_01(weights, values, capacity):
    """
    0-1背包问题
    
    原理：0-1背包问题是指给定一组物品，每种物品有一个重量和一个价值，
    在限定的总重量内，选择某些物品放入背包，使得物品的总价值最大。
    每种物品只能选择放入或不放入。
    
    时间复杂度：O(n * capacity)，其中n是物品数量
    空间复杂度：O(n * capacity)
    
    参数：
        weights: 物品的重量列表
        values: 物品的价值列表
        capacity: 背包的最大容量
    返回：
        背包能容纳的最大价值
    """
    n = len(weights)
    
    # dp[i][j]表示前i个物品在容量为j的背包中能获得的最大价值
    dp = [[0] * (capacity + 1) for _ in range(n + 1)]
    
    for i in range(1, n + 1):
        for j in range(1, capacity + 1):
            if j < weights[i - 1]:
                # 当前物品重量超过背包容量，不放入背包
                dp[i][j] = dp[i - 1][j]
            else:
                # 取放入和不放入中的最大值
                dp[i][j] = max(dp[i - 1][j], dp[i - 1][j - weights[i - 1]] + values[i - 1])
    
    return dp[n][capacity]


def knapsack_01_optimized(weights, values, capacity):
    """
    0-1背包问题（空间优化版）
    
    原理：由于计算dp[i][j]只需要dp[i-1][j]和dp[i-1][j-weights[i-1]]，
    因此可以使用一维数组来优化空间复杂度。
    
    时间复杂度：O(n * capacity)
    空间复杂度：O(capacity)
    
    参数：
        weights: 物品的重量列表
        values: 物品的价值列表
        capacity: 背包的最大容量
    返回：
        背包能容纳的最大价值
    """
    n = len(weights)
    
    # dp[j]表示容量为j的背包能获得的最大价值
    dp = [0] * (capacity + 1)
    
    for i in range(n):
        # 从后往前遍历，避免覆盖之前的结果
        for j in range(capacity, weights[i] - 1, -1):
            dp[j] = max(dp[j], dp[j - weights[i]] + values[i])
    
    return dp[capacity]


def knapsack_unbounded(weights, values, capacity):
    """
    完全背包问题
    
    原理：完全背包问题与0-1背包问题类似，不同之处在于每种物品可以选择放入多次。
    
    时间复杂度：O(n * capacity)
    空间复杂度：O(capacity)
    
    参数：
        weights: 物品的重量列表
        values: 物品的价值列表
        capacity: 背包的最大容量
    返回：
        背包能容纳的最大价值
    """
    n = len(weights)
    
    # dp[j]表示容量为j的背包能获得的最大价值
    dp = [0] * (capacity + 1)
    
    for i in range(n):
        # 从前往后遍历，允许物品被多次选择
        for j in range(weights[i], capacity + 1):
            dp[j] = max(dp[j], dp[j - weights[i]] + values[i])
    
    return dp[capacity]


def coin_change(coins, amount):
    """
    最少硬币找零问题
    
    原理：给定一些硬币的面额和一个目标金额，求用最少的硬币数量组成目标金额。
    如果无法组成，返回-1。
    
    时间复杂度：O(n * amount)，其中n是硬币种类数量
    空间复杂度：O(amount)
    
    参数：
        coins: 硬币的面额列表
        amount: 目标金额
    返回：
        最少需要的硬币数量，如果无法组成则返回-1
    """
    # dp[i]表示组成金额i需要的最少硬币数量
    dp = [float('inf')] * (amount + 1)
    dp[0] = 0
    
    for i in range(1, amount + 1):
        for coin in coins:
            if i >= coin:
                dp[i] = min(dp[i], dp[i - coin] + 1)
    
    return dp[amount] if dp[amount] != float('inf') else -1


def climb_stairs(n):
    """
    爬楼梯问题
    
    原理：假设你正在爬楼梯，需要n步才能到达顶部。每次你可以爬1或2步，
    有多少种不同的方法可以爬到顶部？
    
    时间复杂度：O(n)
    空间复杂度：O(n)
    
    参数：
        n: 楼梯的总步数
    返回：
        不同的爬楼梯方法数
    """
    if n <= 1:
        return 1
    
    # dp[i]表示爬到第i层楼梯的方法数
    dp = [0] * (n + 1)
    dp[0] = 1
    dp[1] = 1
    
    for i in range(2, n + 1):
        # 到达第i层的方法数等于到达第i-1层和第i-2层的方法数之和
        dp[i] = dp[i - 1] + dp[i - 2]
    
    return dp[n]


def climb_stairs_optimized(n):
    """
    爬楼梯问题（空间优化版）
    
    时间复杂度：O(n)
    空间复杂度：O(1)
    
    参数：
        n: 楼梯的总步数
    返回：
        不同的爬楼梯方法数
    """
    if n <= 1:
        return 1
    
    a, b = 1, 1
    for _ in range(2, n + 1):
        a, b = b, a + b
    
    return b
