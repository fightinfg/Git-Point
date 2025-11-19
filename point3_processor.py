#!/usr/bin/env python
# -*- coding: UTF-8 -*-
'''
@Project ：222enhance 
@File    ：point2_processor.py
@IDE     ：PyCharm 
@Author  ：Sun
@Date    ：2025/11/17
'''
import os
import logging
import sys

# 最简单的logging配置 - 一行代码搞定
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s',  #时间 - 日志级别 - 消息
    datefmt='%H:%M:%S',
    handlers=[
                logging.StreamHandler(sys.stdout),  # 输出到控制台
                logging.FileHandler('image_processor.log', encoding='utf-8')  # 输出到文件
            ]
)
class ImageProcessor(object):
    def __init__(self,path):
        self.path = path
        # 获取当前类的logger
        self.logger = logging.getLogger(__name__)

        # 记录初始化信息
        self.logger.info(f"初始化ImageProcessor，处理路径: {path}")
        # 检查路径是否存在
        if not os.path.exists(self.path):
            self.logger.error(f"路径不存在: {self.path}")
            raise FileNotFoundError(f"路径不存在: {self.path}")

    def rename(self):
        self.logger.info("开始重命名操作")
        files = os.listdir(self.path)  # 方法用于返回指定的文件夹包含的文件或文件夹的名字的列表。
        self.logger.debug(f"目录文件列表: {files}")
        for file in files:
            name, ext = os.path.splitext(file)
            if ext == '.png':
                new_name = name + '.jpg'
                try:
                    os.rename(os.path.join(self.path, file), os.path.join(self.path, new_name))
                    self.logger.debug(f"重命名: {file} -> {new_name}")
                except Exception as e:
                    self.logger.error(f"重命名失败 {file}: {e}")
        self.logger.info(f"✅ 全部处理完成")
path='../data/point1'
P1 = ImageProcessor(path)
P1.rename()