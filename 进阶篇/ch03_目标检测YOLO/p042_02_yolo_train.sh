# 出处: 《NVIDIA Jetson AI硬件开发实战：进阶篇》第3章 目标检测YOLO · 印刷第042页 (PDF第52页)
# 上下文: 10 轮，并将初始学习率设为0.01。 ／ 使用YOLOv8 训练检测模型时可参考以下命令，这里我们使用yolov8n.pt 模型，训练

yolo train data=coco8.yaml model=yolov8n.pt epochs=10 lr0=0.01
