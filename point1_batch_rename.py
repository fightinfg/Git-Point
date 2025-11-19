#!/usr/bin/env python
# -*- coding: UTF-8 -*-
'''
@Project ：222enhance
@File    ：point1_batch_rename.py
@IDE     ：PyCharm 
@Author  ：Sun
@Date    ：2025/11/14

目标：
批量重命名文件夹所有图片名字，并改jpg为png
data/point1
'''


import point2_utils

path='../data/point1'
point2_utils.func_rename(path)

'''
import os
path='../data/point1'
files =os.listdir(path) #方法用于返回指定的文件夹包含的文件或文件夹的名字的列表。
print(files)

for file in files:
    name, ext = os.path.splitext(file)
    new_name='img_'+str(name).zfill(4)+ext
    os.rename(os.path.join(path, file), os.path.join(path, new_name))
    print(new_name)
'''




