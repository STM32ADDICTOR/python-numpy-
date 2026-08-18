# 一、ndarray
## 1.ndarry的特性
### 多维性
import numpy as np 
arr0 = np.array(5) #创建一个零维ndarry数组
print(arr0)
print('arr0的维度：',arr0.ndim) #ndim:number of dimensions

arr1 = np.array([1,2,3,4,5]) #创建一个一维ndarry数组
print(arr1)
print('arr1的维度：',arr1.ndim) #ndim:number of dimensions

arr2 = np.array([[1,2,3],[3,4,5]]) #创建一个零维ndarry数组
print(arr2)
print('arr2的维度：',arr2.ndim) #ndim:number of dimensions

#同质性：同一个数组内只能有一种数据类型
arr = np.array([1,'hallo'])
print(arr) #打印出 ‘1’ ‘hallo’,即不同的数据类型会强制转换为相同的数据类型

##ndarray的属性
arr = np.array([[1,2,3],[4,5,6]])
print(arr)
print('数组的形状：',  arr.shape)
print('数组的维度：',  arr.ndim)
print('数组的元素个数：',  arr.size)
print('数组的数据类型：',  arr.dtype)
print('元素的转置：',  arr.T)

arr = np.array([1,2,3])
print(arr)
print('数组的形状：',  arr.shape)
print('数组的维度：',  arr.ndim)
print('数组的元素个数：',  arr.size)
print('数组的数据类型：',  arr.dtype)
print('元素的转置：',  arr.T)

## 3.ndarry的创建
#基础方法
arr = np.array([1,2,3])
list1 = [4,5,6]
arr = np.array(list1,dtype=np.float64)
print(arr)
print(arr.ndim)

#copy
arr1 = np.copy(arr)
print(arr1)
arr1[0] = 8   #arr 与 arr1是两个数组，修改一个不会影响另一个
print(arr1)
print(arr)  

#预定义形状
arr = np.zeros((2,3),dtype=int)  #全零数组
print(arr)  

arr = np.ones((5,8),dtype=int)   #全一数组
print(arr)

arr = np.empty((4,2))   #随机数组，不推荐，运行速度快

arr = np.full((3,4),2025)    #填充

arr1 = np.zeros_like(arr)   #构造一个与括号里数组形状一样的数组。有其它类型的_like

#等差数列
arr = np.arange(1,10,1) #等差生成数组(从一到10，步长1，包含1，不包含10)
print(arr)

#等间隔数列
app = np.linspace(1,10,5) #从一到10，平均地写5个数，取两端点
print(arr)

#对数间隔数列
arr = np.logspace(0,4,2,base=2) #从零到四等距取两个数，以2为底做指数,base默认取10
print(arr)

##特殊矩阵
#单位矩阵（主对角线上为1）
arr = np.eye(3)
print(arr)

#对角矩阵
arr = np.diag([1,2,3])
print(arr)

#随机数组
arr = np.random.rand(2,3)  #两个参数表示形状
print(arr)
#生成范围内浮点数
arr = np.random.uniform(3,6,2,3)  #前两个是随机数取值范围，后两个是形状

#生成指定范围内随机整数
arr = np.random.randint(3,30,(2,3))  #参数意义同上

#生成正态分布
arr = np.random.randn(2,3)  #中心可通过正态加上中心值简单得到

#设置随机种子
np.random.seed(20)
arr = np.random.randint(1,10,(2,5))  #设置同一个随机种子后，同样的随机数生成算法得到的随机数完全相同


##ndarray的数据类型：bool int float complex（复数）
arr = np.array([1,0,1,0],dtype=np.bool)
print(arr)

arr = np.array([1,0,8,0],dtype=np.int8) #注意数的大小不要超int8


##索引与切片
arr = np.random.randint(1,100,30)
print(arr)
print(arr[0])  # 0为索引
print(arr[:])  # 获取全部数据
print(arr[2:5])  #获取从第三个到第5个的数据，不包括第六个
print(arr[arr>10])  #从arr里获取大于10的数据
print(arr[slice(2,15,3)])  #从第三个开始，第16个为止，步长为3

#二维数组的索引与切片
arr = np.random.randint(1,100,(4,8))
print(arr)
print(arr[1,3])
print(arr[1,:])
print(arr[1,2:5])
print(arr[arr>50])
print(arr[2][arr[2]>50])


##ndarray的运算
a = np.array([1,2,3])
b = np.array([4,5,6])
print(a + b)
print(b - a)
print(a * b)
print(a / b)
print(a ** 2)
print(a + 3)

a = np.array([1,2,3]) #1*3
b = np.array([[4],[5],[6]])
print(a + b)

#矩阵乘法
a = np.array([[1,2,3],[4,5,6],[7,8,9]])
a = np.array([[7,8,9],[1,2,3],[4,5,6]])
print(a @ b)


##numpy中的常用函数
#1.基本数学函数
#计算平方根
print(np.sqrt(9))
print(np.array([1,4,9]))
arr = np.array([1,25,81])
print(np.sqrt(arr))

#计算指数
print(np.exp(1))
#计算自然对数
print(np.log(2.71))
print(np.sin(2))

arr = np.array([1,-2,3,-4])
print(np.abs(arr))
print(np.power(arr,3))
print(np.round1([3.2,8.5,7.7,-9.1]))
arr = np.array([1.1,2.6,23.5])
print(np.ceil(arr))
print(np.floor(arr))

np.isnan([1,2,3])
np.isnan([1,2,np.nan,3])

#统计函数
arr = np.random.randint(1,20,8)
print(arr)
print(np.sum([1,2,3]))
print(np.mean(arr))
print(np.median([1,2,4]))
print(np.var(arr))
print(np.std(arr))
print(np.max(arr))
print(np.min(arr))
print(np.argmax(arr))
print(np.argmin(arr))
print(np.percentile(arr,20))
print(np.cumsum(arr))
print(np.cumprod(arr))

##比较函数
print(np.greater([3,4,5,67],4))
print(np.less([3,4,5,67],4))
print(np.equal([3,4,5,67],4))
print(np.equal([3,4,5],[4,4,4]))
print(np.logical_and([0,0],[1,0]))
print(np.logical_not([0,0],[1,0]))
print(np.logical_or([0,0],[1,0]))
print(np.any([0,0,0,1,0,0]))
print(np.all([0,0,0,1,0,0]))
arr = np.array([1,2,3,4,5])
print(np.where(arr>3,arr,0))
print(np.select([],[]))

#排序函数
np.random.seed(0)
arr = np.random.randint(1,200,20)
print(np.sort(arr))
print(np.argsort(arr))
arr.sort()
print(arr)
print(np.unique(arr))

arr1 = np.array([1,2,3])
arr2 = np.array([4,6,8])
print(np.concatenate((arr1,arr2)))
print(np.split(arr,4))
print(np.split(arr,[6,12,18]))
print(np.reshape(arr,(4,5)))







# =============================================================================
# NumPy 完整学习笔记 – 可执行 Python 文件
# 本文件包含 ndarray 的创建、属性、索引切片、运算、常用函数、线性代数、
# 广播、视图/副本、形状操作、合并拆分等，并标注了机器学习/深度学习高频函数。
# 运行环境：Python 3.6+，NumPy 1.19+
# =============================================================================

import numpy as np

# -----------------------------------------------------------------------------
# 一、ndarray（N 维数组对象）
# -----------------------------------------------------------------------------

# 1.1 多维性
print("\n=== 1.1 多维性 ===")

arr0 = np.array(5)                     # 0 维（标量）
print(arr0, '维度：', arr0.ndim)       # ndim 返回维度数

arr1 = np.array([1, 2, 3, 4, 5])       # 1 维
print(arr1, '维度：', arr1.ndim)

arr2 = np.array([[1, 2, 3], [3, 4, 5]]) # 2 维
print(arr2, '维度：', arr2.ndim)

# 1.2 同质性
print("\n=== 1.2 同质性 ===")
arr = np.array([1, 'hello'])
print(arr)   # 全部转为字符串（dtype='<U11'）

# -----------------------------------------------------------------------------
# 2. ndarray 的重要属性
# -----------------------------------------------------------------------------
print("\n=== 2. ndarray 属性 ===")
arr = np.array([[1, 2, 3], [4, 5, 6]])

print('形状 (shape)：', arr.shape)          # (2, 3)
print('维度 (ndim)：', arr.ndim)            # 2
print('元素总数 (size)：', arr.size)        # 6
print('数据类型 (dtype)：', arr.dtype)      # int64
print('每个元素字节数 (itemsize)：', arr.itemsize)
print('转置 (T)：\n', arr.T)                # 二维矩阵转置

arr1d = np.array([1, 2, 3])
print('一维数组转置不变：', arr1d.T)        # 仍是 [1 2 3]

# -----------------------------------------------------------------------------
# 3. ndarray 的创建方法
# -----------------------------------------------------------------------------
print("\n=== 3. 创建 ndarray ===")

# 从列表/元组
arr = np.array([1, 2, 3])
arr = np.array([[1, 2], [3, 4]], dtype=np.float64)  # 指定 dtype
print('指定 float64：\n', arr)

# 显式拷贝
print("\n--- 拷贝 ---")
arr = np.array([1, 2, 3])
arr1 = np.copy(arr)        # 或 arr.copy()
arr1[0] = 8
print('原数组：', arr)     # [1 2 3]
print('副本修改后：', arr1) # [8 2 3]
# 注意：直接赋值 arr1 = arr 是引用，修改会相互影响

# 预填充数组
print("\n--- 预填充 ---")
print('np.zeros((2,3)):\n', np.zeros((2, 3), dtype=int))
print('np.ones((5,8)):\n', np.ones((5, 8), dtype=int))
print('np.empty((4,2)) (内容随机，仅占位):\n', np.empty((4, 2)))
print('np.full((3,4), 2025):\n', np.full((3, 4), 2025))

# 依据已有形状创建
arr_ex = np.array([[1, 2], [3, 4]])
print('np.zeros_like(arr_ex):\n', np.zeros_like(arr_ex))
print('np.ones_like(arr_ex):\n', np.ones_like(arr_ex))
print('np.full_like(arr_ex, 7):\n', np.full_like(arr_ex, 7))

# 等差数列
print("\n--- 等差数列 ---")
print('np.arange(1,10,1):', np.arange(1, 10, 1))   # [1 2 ... 9]
print('np.arange(10):', np.arange(10))              # 0~9

# 等间隔线性数列
print("\n--- 等间隔线性数列 ---")
print('np.linspace(1,10,5):', np.linspace(1, 10, 5))  # 包含端点

# 对数间隔数列
print("\n--- 对数间隔数列 ---")
print('np.logspace(0,4,2,base=2):', np.logspace(0, 4, 2, base=2))  # [1. 16.]
print('np.logspace(0,2,3):', np.logspace(0, 2, 3))  # base=10 → [1., 10., 100.]

# 特殊矩阵
print("\n--- 特殊矩阵 ---")
print('np.eye(3):\n', np.eye(3))
print('np.diag([1,2,3]):\n', np.diag([1, 2, 3]))

# 随机数组（机器学习重点）
print("\n--- 随机数组（【AI重点】） ---")
np.random.seed(42)  # 固定随机种子，保证可重复
print('np.random.rand(2,3):\n', np.random.rand(2, 3))          # [0,1) 均匀
print('np.random.uniform(3,6,size=(2,3)):\n', np.random.uniform(3, 6, size=(2,3)))
print('np.random.randint(3,30,size=(2,3)):\n', np.random.randint(3, 30, size=(2,3)))
print('np.random.randn(2,3):\n', np.random.randn(2, 3))        # 标准正态
print('np.random.normal(loc=5, scale=2, size=(2,3)):\n', 
      np.random.normal(loc=5, scale=2, size=(2,3)))            # 指定均值和标准差

# 数据类型注意溢出
print("\n--- 数据类型 ---")
arr_int8 = np.array([1, 0, 8, 0], dtype=np.int8)
print('int8 数组：', arr_int8)
# 若数值超过127会溢出，应避免

# -----------------------------------------------------------------------------
# 4. 索引与切片
# -----------------------------------------------------------------------------
print("\n=== 4. 索引与切片 ===")

arr = np.random.randint(1, 100, 30)
print('原数组：', arr)
print('arr[0]：', arr[0])
print('arr[:]：', arr[:])
print('arr[2:5]：', arr[2:5])                 # 不含索引5
print('arr[arr>10] (布尔索引)：', arr[arr > 10])
print('arr[slice(2,15,3)]：', arr[slice(2, 15, 3)])  # 等同于 arr[2:15:3]

# 二维索引切片
arr2d = np.random.randint(1, 100, (4, 8))
print('\n二维数组 arr2d:\n', arr2d)
print('arr2d[1,3]：', arr2d[1, 3])
print('arr2d[1,:]：', arr2d[1, :])
print('arr2d[1,2:5]：', arr2d[1, 2:5])
print('arr2d[arr2d>50] (扁平结果)：', arr2d[arr2d > 50])
print('arr2d[2][arr2d[2]>50]：', arr2d[2][arr2d[2] > 50])

# -----------------------------------------------------------------------------
# 5. 视图与副本
# -----------------------------------------------------------------------------
print("\n=== 5. 视图与副本 ===")
arr = np.arange(10)
view = arr[1:5]          # 视图，共享内存
view[0] = 99
print('修改视图后原数组：', arr)   # 原数组被改变

copy_arr = arr.copy()    # 独立副本
copy_arr[0] = 0
print('原数组不变：', arr)

# -----------------------------------------------------------------------------
# 6. 形状操作
# -----------------------------------------------------------------------------
print("\n=== 6. 形状操作 ===")
arr = np.arange(20)
reshaped = arr.reshape((4, 5))           # 总元素数不变
print('reshape(4,5):\n', reshaped)
# 使用 -1 自动推断
reshaped_auto = arr.reshape(4, -1)       # 自动计算列数
print('reshape(4,-1):\n', reshaped_auto)

flat = arr.flatten()                     # 返回副本
ravel = arr.ravel()                      # 返回视图（尽可能）
print('flatten:', flat)
print('ravel:', ravel)

# 高维转置
arr3d = np.random.rand(2, 3, 4)
print('arr3d 形状:', arr3d.shape)
trans = arr3d.transpose((2, 0, 1))       # 交换维度
print('transpose((2,0,1)) 形状:', trans.shape)
print('T 转置形状:', arr3d.T.shape)       # 默认反转所有维度

# -----------------------------------------------------------------------------
# 7. 合并与拆分
# -----------------------------------------------------------------------------
print("\n=== 7. 合并与拆分 ===")
a = np.array([1, 2, 3])
b = np.array([4, 6, 8])
print('a:', a, 'b:', b)
print('np.concatenate((a,b)):', np.concatenate((a, b)))
print('np.vstack((a,b)):\n', np.vstack((a, b)))
print('np.hstack((a,b)):', np.hstack((a, b)))
print('np.stack((a,b), axis=1):\n', np.stack((a, b), axis=1))

# 拆分
arr_split = np.arange(20)
print('np.split(arr_split, 4):', np.split(arr_split, 4))   # 等分4份
print('np.split(arr_split, [6,12,18]):', np.split(arr_split, [6, 12, 18]))

arr2d_split = np.arange(24).reshape(4, 6)
print('垂直分割 vsplit:', np.vsplit(arr2d_split, 2))
print('水平分割 hsplit:', np.hsplit(arr2d_split, 2))

# -----------------------------------------------------------------------------
# 8. 广播（Broadcasting）— 重要概念
# -----------------------------------------------------------------------------
print("\n=== 8. 广播（Broadcasting）【AI重点】 ===")
a = np.array([1, 2, 3])          # shape (3,)
b = np.array([[4], [5], [6]])    # shape (3,1)
print('a + b (广播为3x3):\n', a + b)
# 规则：从尾部维度比较，相等或一方为1则兼容

# -----------------------------------------------------------------------------
# 9. 数组运算（逐元素与矩阵乘法）
# -----------------------------------------------------------------------------
print("\n=== 9. 数组运算 ===")
a = np.array([1, 2, 3])
b = np.array([4, 5, 6])
print('a + b:', a + b)
print('b - a:', b - a)
print('a * b:', a * b)
print('a / b:', a / b)
print('a ** 2:', a ** 2)
print('a + 3:', a + 3)           # 标量广播

# 矩阵乘法（点积）
A = np.array([[1, 2, 3], [4, 5, 6], [7, 8, 9]])
B = np.array([[7, 8, 9], [1, 2, 3], [4, 5, 6]])
print('A @ B (矩阵乘法):\n', A @ B)          # Python 3.5+ 推荐
print('np.dot(A,B):\n', np.dot(A, B))
print('A.dot(B):\n', A.dot(B))

# -----------------------------------------------------------------------------
# 10. 轴（axis）操作
# -----------------------------------------------------------------------------
print("\n=== 10. 轴操作（axis）【AI重点】 ===")
arr_axis = np.array([[1, 2, 3], [4, 5, 6]])
print('arr_axis:\n', arr_axis)
print('np.sum(arr_axis, axis=0) (列求和):', np.sum(arr_axis, axis=0))  # [5 7 9]
print('np.sum(arr_axis, axis=1) (行求和):', np.sum(arr_axis, axis=1))  # [6 15]

# -----------------------------------------------------------------------------
# 二、NumPy 常用函数（按功能分类）
# -----------------------------------------------------------------------------

# 2.1 数学函数（逐元素）
print("\n=== 2.1 数学函数 ===")
print('np.sqrt(9):', np.sqrt(9))
arr_math = np.array([1, 25, 81])
print('np.sqrt(arr_math):', np.sqrt(arr_math))
print('np.exp(1):', np.exp(1))
print('np.log(2.71):', np.log(2.71))
print('np.sin(2):', np.sin(2))
arr_abs = np.array([1, -2, 3, -4])
print('np.abs(arr_abs):', np.abs(arr_abs))
print('np.power(arr_abs, 3):', np.power(arr_abs, 3))
print('np.round([3.2,8.5,7.7,-9.1]):', np.round([3.2, 8.5, 7.7, -9.1]))
print('np.ceil([1.1,2.6,23.5]):', np.ceil([1.1, 2.6, 23.5]))
print('np.floor([1.1,2.6,23.5]):', np.floor([1.1, 2.6, 23.5]))
print('np.isnan([1,2,np.nan,3]):', np.isnan([1, 2, np.nan, 3]))

# 2.2 统计函数（机器学习重点）
print("\n=== 2.2 统计函数【AI重点】 ===")
arr_stat = np.random.randint(1, 20, 8)
print('arr_stat:', arr_stat)
print('np.sum(arr_stat):', np.sum(arr_stat))
print('np.mean(arr_stat):', np.mean(arr_stat))
print('np.median(arr_stat):', np.median(arr_stat))
print('np.var(arr_stat):', np.var(arr_stat))
print('np.std(arr_stat):', np.std(arr_stat))
print('np.max(arr_stat):', np.max(arr_stat))
print('np.min(arr_stat):', np.min(arr_stat))
print('np.argmax(arr_stat) (最大值索引):', np.argmax(arr_stat))
print('np.argmin(arr_stat) (最小值索引):', np.argmin(arr_stat))
print('np.percentile(arr_stat, 20):', np.percentile(arr_stat, 20))
print('np.cumsum(arr_stat):', np.cumsum(arr_stat))
print('np.cumprod(arr_stat):', np.cumprod(arr_stat))

# 2.3 比较与逻辑函数
print("\n=== 2.3 比较与逻辑函数【AI重点】 ===")
print('np.greater([3,4,5,67],4):', np.greater([3, 4, 5, 67], 4))
print('np.less([3,4,5,67],4):', np.less([3, 4, 5, 67], 4))
print('np.equal([3,4,5,67],4):', np.equal([3, 4, 5, 67], 4))
print('np.logical_and([True, False], [True, True]):', np.logical_and([True, False], [True, True]))
# 注意 logical_not 只接受一个数组
print('np.logical_not([True, False, True]):', np.logical_not([True, False, True]))
print('np.logical_or([False, False], [True, False]):', np.logical_or([False, False], [True, False]))
print('np.any([0,0,0,1,0,0]):', np.any([0, 0, 0, 1, 0, 0]))
print('np.all([0,0,0,1,0,0]):', np.all([0, 0, 0, 1, 0, 0]))
arr_where = np.array([1, 2, 3, 4, 5])
print('np.where(arr_where>3, arr_where, 0):', np.where(arr_where > 3, arr_where, 0))
# np.select 示例
conditions = [arr_where < 3, arr_where > 4]
choices = [arr_where, arr_where * 2]
print('np.select 多条件:', np.select(conditions, choices, default=0))

# 2.4 排序与集合操作
print("\n=== 2.4 排序与集合操作 ===")
np.random.seed(0)
arr_sort = np.random.randint(1, 200, 20)
print('arr_sort:', arr_sort)
print('np.sort(arr_sort) (返回副本):', np.sort(arr_sort))
print('np.argsort(arr_sort) (排序索引):', np.argsort(arr_sort))
arr_sort.sort()   # 原地排序
print('原地排序后:', arr_sort)
print('np.unique(arr_sort):', np.unique(arr_sort))

# -----------------------------------------------------------------------------
# 三、线性代数（numpy.linalg）— 机器学习核心
# -----------------------------------------------------------------------------
print("\n=== 三、线性代数（numpy.linalg）【AI重点】 ===")
A_lin = np.array([[1, 2], [3, 4]])
B_lin = np.array([[5, 6], [7, 8]])
print('A:\n', A_lin)
print('np.linalg.inv(A):\n', np.linalg.inv(A_lin))   # 逆矩阵
print('np.linalg.det(A):', np.linalg.det(A_lin))     # 行列式
eigvals, eigvecs = np.linalg.eig(A_lin)
print('特征值:', eigvals)
print('特征向量:\n', eigvecs)
# 范数
vec = np.array([3, 4])
print('L2 范数:', np.linalg.norm(vec))               # 默认 L2
print('L1 范数:', np.linalg.norm(vec, ord=1))
# 解线性方程组 Ax = b
b_lin = np.array([10, 20])
x = np.linalg.solve(A_lin, b_lin)
print('解 Ax=b:', x)

# SVD 分解（常用于降维、推荐系统）
U, S, Vt = np.linalg.svd(A_lin)
print('SVD - U:\n', U)
print('SVD - S:', S)
print('SVD - Vt:\n', Vt)

# -----------------------------------------------------------------------------
# 四、进阶技巧（简要示例）
# -----------------------------------------------------------------------------
print("\n=== 四、进阶技巧 ===")

# 4.1 花式索引
arr_fancy = np.arange(12).reshape(3, 4)
rows = [0, 2]
cols = [1, 3]
print('arr_fancy:\n', arr_fancy)
print('arr_fancy[np.ix_(rows, cols)] (组合索引):\n', arr_fancy[np.ix_(rows, cols)])

# 4.2 Einstein 求和（einsum）
a_ein = np.random.rand(2, 3)
b_ein = np.random.rand(3, 4)
c_ein = np.einsum('ij,jk->ik', a_ein, b_ein)   # 矩阵乘法
print('einsum 矩阵乘法结果形状:', c_ein.shape)

# 4.3 结构化数组（类似表格）
dtype = [('name', 'U10'), ('age', 'i4'), ('score', 'f8')]
data = np.array([('Alice', 25, 92.5), ('Bob', 30, 88.0)], dtype=dtype)
print('结构化数组:\n', data)
print('访问 age 字段:', data['age'])

# -----------------------------------------------------------------------------
# 五、与机器学习/深度学习特别相关的函数总结（已在前文标注【AI重点】）
# 以下仅列出常用组合示例
# -----------------------------------------------------------------------------
print("\n=== 五、AI 常用组合示例 ===")

# 1. 数据标准化 (Z-score)
data_raw = np.random.randint(50, 150, (100, 5))  # 100样本，5特征
mean = np.mean(data_raw, axis=0)
std = np.std(data_raw, axis=0)
data_norm = (data_raw - mean) / std
print('标准化后均值 (近似0):', np.mean(data_norm, axis=0))
print('标准化后标准差 (近似1):', np.std(data_norm, axis=0))

# 2. Softmax 函数（用于多分类）
def softmax(x):
    exp_x = np.exp(x - np.max(x, axis=-1, keepdims=True))  # 数值稳定
    return exp_x / np.sum(exp_x, axis=-1, keepdims=True)

logits = np.array([[1.0, 2.0, 3.0], [1.0, 2.0, 3.0]])
probs = softmax(logits)
print('Softmax 概率:\n', probs)
print('每行概率和:', np.sum(probs, axis=1))

# 3. 交叉熵损失（分类任务）
y_true = np.array([[0, 1, 0], [0, 0, 1]])   # one-hot 标签
y_pred = np.array([[0.1, 0.8, 0.1], [0.2, 0.3, 0.5]])
loss = -np.sum(y_true * np.log(y_pred + 1e-12)) / y_true.shape[0]
print('交叉熵损失:', loss)

# 4. 权重初始化（常用 Xavier / He）
# 例如 He 初始化（适用于 ReLU）
fan_in = 256
weight = np.random.randn(256, 128) * np.sqrt(2.0 / fan_in)
print('He初始化权重均值:', np.mean(weight), '标准差:', np.std(weight))

# 5. 批次数据合并
batch1 = np.random.rand(32, 64)
batch2 = np.random.rand(32, 64)
batch_all = np.concatenate([batch1, batch2], axis=0)  # 沿批次拼接
print('合并后批次形状:', batch_all.shape)

# 6. 梯度裁剪
grad = np.random.randn(10) * 5
max_norm = 2.0
norm = np.linalg.norm(grad)
if norm > max_norm:
    grad = grad * (max_norm / norm)
print('裁剪后梯度范数:', np.linalg.norm(grad))

# 7. 保存与加载（用于模型参数）
arr_save = np.array([1, 2, 3])
np.save('temp_arr.npy', arr_save)
loaded = np.load('temp_arr.npy')
print('加载的数组:', loaded)
# 清理临时文件（可选）
import os
os.remove('temp_arr.npy')

# -----------------------------------------------------------------------------
# 六、常见注意事项（注释提醒）
# -----------------------------------------------------------------------------
# 1. 视图 vs 副本：切片返回视图，修改可能污染原数据；用 .copy() 确保独立。
# 2. 整数除法：/ 返回浮点数，// 返回整数。
# 3. 浮点数比较：不要用 ==，用 np.isclose。
# 4. 随机种子：设置 np.random.seed 保证可重复。
# 5. 轴方向：axis=0 向下（行方向），axis=1 向右（列方向）。
# 6. 广播可能产生大临时数组，注意内存。
# 7. 缺失值 np.nan：使用 np.nansum, np.nanmean 跳过。
# 8. 排序稳定性：argsort 默认快速排序（不稳定），可用 kind='stable'。

print("\n=== 学习笔记结束，所有示例已执行 ===")