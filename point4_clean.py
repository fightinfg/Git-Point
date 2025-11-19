#!/usr/bin/env python
# -*- coding: UTF-8 -*-
'''
@Project ：222enhance 
@File    ：point4_clean.py
@IDE     ：PyCharm 
@Author  ：Sun
@Date    ：2025/11/18
'''

import pandas as pd
import logging
import sys
import chardet

# 最简单的logging配置 - 一行代码搞定
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s',  #时间 - 日志级别 - 消息
    datefmt='%H:%M:%S',
    handlers=[
                logging.StreamHandler(sys.stdout),  # 输出到控制台
            ]
)



logging.info("开始读取数据")
df = pd.read_csv('../data/point4/data.csv')
logging.debug(f"CSV数据: {df}")
logging.info("读取成功")


logging.info("删除空值")
new_df=df.dropna()
logging.debug(f"删除控制后CSV数据: {new_df}")


logging.info("只删除在关键列有缺失值的行")
df_dropped_key = df.dropna(subset=['sales_amount', 'cost_price', 'date'])
logging.debug(f"只删除在关键列有缺失值的行后CSV数据: {df_dropped_key}")

logging.info("分组统计")
logging.info("统计1:不同地区销售额均值")
grouped1 = df.groupby('sales_region')['sales_amount'].sum()

logging.info("统计2:不同地区各类数据")
category_stats = df.groupby('category').agg({
    'sales_amount': ['sum', 'mean', 'max', 'min'],
    'cost_price': 'mean',
    'quantity': 'sum'
}).round(2)  # .round(2)对结果进行四舍五入，保留两位小数
print("\n按产品类别统计:")
print(category_stats)

category_stats.to_csv('summary.csv', index=False, encoding='utf-8')
logging.info("保存分组统计至summary.csv")