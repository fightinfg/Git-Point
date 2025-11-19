#!/usr/bin/env python
# -*- coding: UTF-8 -*-
'''
@Project ：222enhance 
@File    ：point2_utils.py
@IDE     ：PyCharm 
@Author  ：Sun
@Date    ：2025/11/16
'''
import os

def func_rename(path):
    files = os.listdir(path)  # 方法用于返回指定的文件夹包含的文件或文件夹的名字的列表。
    print(files)
    for file in files:
        name, ext = os.path.splitext(file)
        if ext == '.png':
            new_name = name + '.jpg'
            os.rename(os.path.join(path, file), os.path.join(path, new_name))