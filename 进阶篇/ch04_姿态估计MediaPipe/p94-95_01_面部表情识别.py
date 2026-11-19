# 出处: 《NVIDIA Jetson AI硬件开发实战：进阶篇》第4章 姿态估计MediaPipe · 印刷第94-95页 (PDF第104页, PDF第105页)
# 上下文: 率计算、字体样式等设定全局变量。 ／ 接下来，使用MediaPipe 编写面部表情识别程序。首先，引入需要的包，并为后续帧

#!/usr/bin/env python3
# encoding: utf-8

"""
面部表情识别
"""

import cv2
import numpy as np
import mediapipe as mp
from mediapipe.tasks import python
from mediapipe.tasks.python import vision
import time

from mediapipe import solutions
from mediapipe.framework.formats import landmark_pb2
import matplotlib.pyplot as plt

# 全局变量，用于计算帧率
COUNTER, FPS = 0, 0
START_TIME = time.time()
DETECTION_RESULT = None

# 可视化参数
text_left_margin = 10                      # 文本的左边距
fps_text_vertical_position = 30            # 帧率文本的垂直位置
text_vertical_position = 70                # 其他文本的垂直位置（例如表情文本）
default_text_color = (0, 255, 0)           # 文字颜色（绿色）
text_face_expression_color = (0, 128, 255) # 文字颜色（橙色）
font_size = 1
font_thickness = 2                         # 增加厚度以提高可见性
fps_avg_frame_count = 10
