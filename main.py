"""

实验一 基于Python的电商销售数据分析与管理决策模拟

一、实验背景
假设你是一家电商公司的数据分析实习生，需完成以下任务：
1.搭建Python环境：为公司配置数据分析工具。
2.处理基础销售数据：整理销售额、客户信息等。
3.分析销售趋势：通过数据结构与函数提取关键指标。
4.生成可视化报告：为管理层提供决策支持。

二、实验任务
1．Python环境搭建与基础操作
任务描述：
1.使用Anaconda，创建新的虚拟环境。
2.启动Jupyter Notebook，创建.ipynb，编写以下代码：
print("电商销售数据分析项目启动！")
3.在Jupyter Notebook中为虚拟环境安装numpy, pandas, matplotlib库。
4.用Markdown单元格说明Python在电商管理中的应用（如用户行为分析、库存预测）。

"""

print("电商销售数据分析项目启动！")

# 导入库，测试环境是否正确
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

print("✅ 环境配置成功！")
print(f"NumPy 版本: {np.__version__}")
print(f"Pandas 版本: {pd.__version__}")