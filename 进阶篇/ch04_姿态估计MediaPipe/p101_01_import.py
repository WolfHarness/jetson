# 出处: 《NVIDIA Jetson AI硬件开发实战：进阶篇》第4章 姿态估计MediaPipe · 印刷第101页 (PDF第111页)
# 上下文: 接下来，使用MediaPipe 构建三维物体检测程序。首先，引入需要的包。 ／ 对接，提升用户体验。

#!/usr/bin/env python3
# encoding: utf-8
import mediapipe as mp
import cv2 as cv
import time

mp_drawing = mp.solutions.drawing_utils
mp_objectron = mp.solutions.objectron

# 定义Objectron支持的模型名称
MODEL_NAMES = ['Shoe', 'Chair', 'Cup', 'Camera']
