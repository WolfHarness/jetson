# 出处: 《NVIDIA Jetson AI硬件开发实战：进阶篇》第3章 目标检测YOLO · 印刷第042页 (PDF第52页)
# 上下文: 其进行预测： ／ YOLOv8 可以直接将视频流作为输入源，参考以下命令使用预训练的图像分割模型对

yolo predict model=yolov8n-seg.pt source='<URL> or <File Path>' imgsz=320
