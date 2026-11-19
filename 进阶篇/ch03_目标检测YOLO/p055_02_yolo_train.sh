# 出处: 《NVIDIA Jetson AI硬件开发实战：进阶篇》第3章 目标检测YOLO · 印刷第055页 (PDF第65页)
# 上下文: 如果没有特别的需求，可以使用官方提供的预训练模型： ／ 较大差异，具体可参考表3-1。

yolo train model=yolov8n.yaml data=data.yaml epochs=50 batch=16 imgsz=640 device=0 lr0=0.01 warmup_epochs=3
