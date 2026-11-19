# 出处: 《NVIDIA Jetson AI硬件开发实战：进阶篇》第3章 目标检测YOLO · 印刷第047页 (PDF第57页)
# 上下文: 如果读者需要使用自己的模型文件，可以追加相关参数，可参考如下命令。 ／ 高帧率，从而满足实时应用需求。

yolo predict detect source=0 show model=best.pt imgsz=480
