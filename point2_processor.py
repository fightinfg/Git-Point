#!/usr/bin/env python
# -*- coding: UTF-8 -*-
'''
@Project ：222enhance 
@File    ：point2_processor.py
@IDE     ：PyCharm 
@Author  ：Sun
@Date    ：2025/11/16
'''
import os
class ImageProcessor(object):
    def __init__(self,path):
        self.path = path

    def rename(self):
        files = os.listdir(self.path)  # 方法用于返回指定的文件夹包含的文件或文件夹的名字的列表。
        print(files)
        for file in files:
            name, ext = os.path.splitext(file)
            if ext == '.jpg':
                new_name = name + '.png'
                os.rename(os.path.join(self.path, file), os.path.join(self.path, new_name))

path='../data/point1'
P1 = ImageProcessor(path)
P1.rename()