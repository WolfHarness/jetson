# 出处: 《NVIDIA Jetson AI硬件开发实战：进阶篇》第4章 姿态估计MediaPipe · 印刷第089页 (PDF第99页)
# 上下文: 以及绘图样式控制。 ／ MediaPipe 通过以下三个常用组件，依次完成手部关键点跟踪、手部关键点连接绘图，

# 用于手部关键点的检测和跟踪
mp_hands = mp.solutions.hands

#绘制手部关键点及其相互连接的线段
mp_drawing = mp.solutions.drawing_utils

#提供默认的绘图样式
mp_drawing_styles = mp.solutions.drawing_styles
