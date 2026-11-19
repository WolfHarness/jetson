# 出处: 《NVIDIA Jetson AI硬件开发实战：进阶篇》第4章 姿态估计MediaPipe · 印刷第86-87页 (PDF第96页, PDF第97页)
# 上下文: 首先，导入必要的依赖包，并进行一些简要的初始条件配置，代码如下所示。 ／ hand_gesture_recognizer.py。

#!/usr/bin/env python3
# encoding: utf-8
"""
识别特定手势动作：
0 - Unrecognized Gesture, label: Unknown
1 - Closed Fist, label: Closed_Fist
2 - Open Palm, label: Open_Palm
3 - Pointing Up, label: Pointing_Up
4 - Thumbs Down, label: Thumb_Down
5 - Thumbs Up, label: Thumb_Up
6 - Victory, label: Victory
7 - Love, label: ILoveYou
"""

import time
import cv2
import mediapipe as mp
from mediapipe.tasks.python.vision import GestureRecognizer, GestureRecognizerOptions, GestureRecognizerResult
from mediapipe.framework.formats import landmark_pb2

# 全局变量，用于计算帧率
COUNTER, FPS = 0, 0
START_TIME = time.time()
DETECTION_RESULT = None

# 可视化参数
FONT_SIZE = 1                          # 字体大小
FONT_THICKNESS = 1                     # 字体厚度
MARGIN = 10                            # 边距像素
HANDEDNESS_TEXT_COLOR = (88, 205, 54)  # 手势文本颜色（绿色）
BACKGROUND_COLOR = (0, 0, 0)           # 底色（黑色）

# 保存手势文本以供显示
gesture_text = "No gesture detected."
