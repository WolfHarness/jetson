# 出处: 《NVIDIA Jetson AI硬件开发实战：进阶篇》第3章 目标检测YOLO · 印刷第065页 (PDF第75页)
# 上下文: 使用编码方式导入依赖包，并加载COCO 数据集。 ／ 2. 导入依赖包并加载数据集

import time
from ultralytics import YOLO
import os
import cv2
import onnxruntime as ort
import numpy as np

# 指定COCO验证集的图片目录
image_dir = 'coco/images/val2017/'

# 遍历目录下的所有图片文件（.jpg）
images = [os.path.join(image_dir, file) for file in os.listdir(image_dir) if file.endswith('.jpg')]
