# 出处: 《NVIDIA Jetson AI硬件开发实战：进阶篇》第6章 JetsonAI视觉云台 · 印刷第149页 (PDF第159页)
# 上下文: 这里开始使用YOLO 模型进行目标识别，并将识别结果回传回来。

# 使用 YOLO 模型对当前帧进行目标检测
results = model(frame)
# 将检测结果绘制到当前帧上
processed_frame = results[0].plot()
