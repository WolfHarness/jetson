# 出处: 《NVIDIA Jetson AI硬件开发实战：进阶篇》第3章 目标检测YOLO · 印刷第043页 (PDF第53页)
# 上下文: 我们可以参考以下命令，将YOLO 模型导出为ONNX 格式： ／ 在这个过程中，需要先将模型格式转换为ONNX 格式。

yolo export model=yolov8n-cls.pt format=onnx imgsz=224,128
