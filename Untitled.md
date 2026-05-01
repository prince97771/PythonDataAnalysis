```python
print("电商分析项目启动。")
```

    电商分析项目启动。
    


```python
import pandas as pd
import numpy as np
import matplotlib.pyplot as mlb
```


```python
print(np.__version__)
```

    2.4.4
    

# Python在电商管理中的应用
1. 用户行为分析：通过Python对用户浏览、加购、下单数据进行清洗与统计，分析用户偏好、购买习惯，实现精准营销。
2. 销售数据分析：利用Pandas处理每日/每月销售额、订单量数据，挖掘销售规律与高峰期。
3. 库存预测：结合历史销量数据，通过建模实现商品库存需求量预测，避免缺货或积压。
4. 数据可视化：使用Matplotlib绘制销售趋势图、品类占比图，为管理层提供直观决策依据。
5. 自动化报表：自动生成每日销售报表，减少人工统计工作量。


```python
# 某电商客户数据集  
customer_id = "M2023001"  
age = 35  
purchase_history = [159.9, 299.0, 89.5]  
is_vip = True  

# 计算累计消费金额（使用sum函数）  
total = sum(purchase_history)
print("累计消费金额：", total)

# 判断是否符合VIP升级条件（累计消费>500且年龄<40）
if total >= 500 and age < 40:
    print("符合vip升级条件")
else:
    print("不符合vip升级条件")
```

    累计消费金额： 548.4
    符合vip升级条件
    


```python
min_stock = {"笔记本": 120, "鼠标": 85, "键盘": 45}
current_stock = {"笔记本": 100, "鼠标": 50, "键盘": 30}
# 遍历检查库存量，打印需补货的商品名称  
for cs in min_stock:
    if current_stock[cs] <= min_stock[cs]:
        print(f"{cs}需要补货")
# 若库存比安全值低20%，发送邮件提醒（用print模拟）
for cs in min_stock:
    if current_stock[cs] <= min_stock[cs] * 0.8:
        print(f"邮件提醒，{cs}储量已低于安全值百分之20")
```

    笔记本需要补货
    鼠标需要补货
    键盘需要补货
    邮件提醒，鼠标储量已低于安全值百分之20
    邮件提醒，键盘储量已低于安全值百分之20
    


```python
#创建字典customer_data，存储客户信息（至少3条记录），格式如下：
customer_data = [  
    {"id": 101, "name": "张三", "purchase_amount": 800, "vip": True},
    {"id": 102, "name": "李四", "purchase_amount": 1500, "vip": False},
    {"id": 103, "name": "王五", "purchase_amount": 700, "vip": True}
]  
#编写程序，输出VIP客户名单及总消费金额。
for c in customer_data:
    if c["vip"] == True:
        print(f"vip客户名单：{c["name"]}，消费金额：{c["purchase_amount"]}")
        
```

    vip客户名单：张三，消费金额：800
    vip客户名单：王五，消费金额：700
    


```python
#集合操作
#某次促销活动中，用户兴趣标签为tags1 = {"母婴", "家电", "美妆"}和tags2 = {"美妆", "数码", "母婴"}，计算两类用户的共同兴趣标签。
tags1 = {"母婴", "家电", "美妆"}
tags2 = {"美妆", "数码", "母婴"}

common_tags = tags1 & tags2  

print("两类用户的共同兴趣标签：", common_tags)
```

    两类用户的共同兴趣标签： {'美妆', '母婴'}
    


```python
#函数与模块调用
#任务描述：
#自定义函数
#编写函数calculate_profit(revenue, cost)，计算毛利润（利润=收入-成本）。
#编写函数analyze_sales(sales_list)，输入销售额列表，返回最大值、最小值和平均值。
#提供以上2个函数的调用示例。

def calculate_profit(revenue, cost):
    netprofit = revenue - cost
    return netprofit

def analyze_sales(sales_list):

    max_sale = max(sales_list)
    min_sale = min(sales_list)
    avg_sale = sum(sales_list) / len(sales_list)

    return max_sale, min_sale, avg_sale

profit = calculate_profit(10000, 3500)
print(f"毛利润：{profit} 元")

print(" ")
sales = [1200, 1500, 980, 2100, 1600]
max_val, min_val, avg_val = analyze_sales(sales)
print(f"销售额最大值：{max_val}")
print(f"销售额最小值：{min_val}")
print(f"销售额平均值：{avg_val:.2f}")
    
```

    毛利润：6500 元
     
    销售额最大值：2100
    销售额最小值：980
    销售额平均值：1476.00
    


```python
#使用datetime模块标注当前日期。
import datetime
now = datetime.datetime.now()
print("当前日期：", now.date())
print("当前时间：", now.strftime("%H:%M:%S"))
```

    当前日期： 2026-05-01
    当前时间： 16:16:35
    


```python

```
