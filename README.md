# 算法学习Python项目

这是一个用于算法学习的Python项目，包含了常用算法的实现、测试用例和使用示例。

## 项目结构

```
.\
├── algorithms/          # 算法实现目录
│   ├── sorting/        # 排序算法
│   │   └── sorting.py  # 排序算法实现
│   ├── searching/      # 查找算法
│   │   └── searching.py# 查找算法实现
│   └── dynamic_programming/  # 动态规划算法
│       └── dynamic_programming.py  # 动态规划算法实现
├── tests/              # 测试用例目录
│   ├── test_sorting.py         # 排序算法测试
│   ├── test_searching.py       # 查找算法测试
│   ├── test_dynamic_programming.py  # 动态规划算法测试
│   └── run_all_tests.py        # 测试运行器
├── examples/           # 使用示例目录
│   ├── sorting_example.py      # 排序算法示例
│   ├── searching_example.py    # 查找算法示例
│   └── dynamic_programming_example.py  # 动态规划算法示例
└── README.md           # 项目说明文档
```

## 算法实现

### 1. 排序算法

- **冒泡排序 (Bubble Sort)**
- **选择排序 (Selection Sort)**
- **插入排序 (Insertion Sort)**
- **快速排序 (Quick Sort)**
- **归并排序 (Merge Sort)**
- **希尔排序 (Shell Sort)**

### 2. 查找算法

- **线性查找 (Linear Search)**
- **二分查找 (Binary Search)**：迭代版本和递归版本
- **插值查找 (Interpolation Search)**
- **斐波那契查找 (Fibonacci Search)**

### 3. 动态规划算法

- **斐波那契数列 (Fibonacci Sequence)**：基本版本和优化版本
- **最长公共子序列 (Longest Common Subsequence, LCS)**
- **最长递增子序列 (Longest Increasing Subsequence, LIS)**：O(n²)版本和O(n log n)优化版本
- **0-1背包问题 (0-1 Knapsack Problem)**：基本版本和空间优化版本
- **完全背包问题 (Unbounded Knapsack Problem)**
- **最少硬币找零问题 (Coin Change Problem)**
- **爬楼梯问题 (Climbing Stairs Problem)**：基本版本和空间优化版本

## 每个算法实现包含以下内容

- **详细注释**：说明算法原理
- **时间复杂度分析**：最好情况、平均情况、最坏情况
- **空间复杂度分析**
- **参数说明**和**返回值说明**

## 测试用例

每个算法都有对应的单元测试用例，使用Python的`unittest`框架实现。测试用例覆盖了：
- 正常情况
- 边界情况（如空数组、单元素数组）
- 特殊情况（如有重复元素）

## 使用说明

### 运行示例

```bash
# 运行排序算法示例
python examples/sorting_example.py

# 运行查找算法示例
python examples/searching_example.py

# 运行动态规划算法示例
python examples/dynamic_programming_example.py
```

### 运行测试

```bash
# 运行所有测试
python tests/run_all_tests.py
```

## 技术要求

- Python 3.8 及以上版本
- 代码风格符合 PEP 8 规范

## 如何学习使用

1. **阅读算法实现**：查看`algorithms`目录下的各个算法文件，了解算法的实现细节和原理
2. **运行示例代码**：通过`examples`目录下的示例文件，了解如何使用这些算法
3. **查看测试用例**：通过`tests`目录下的测试文件，了解算法的测试方法和边界情况
4. **自己动手练习**：尝试修改或扩展这些算法，加深理解

## 贡献

欢迎提交issue和pull request来改进这个项目！

## 许可证

本项目采用MIT许可证。