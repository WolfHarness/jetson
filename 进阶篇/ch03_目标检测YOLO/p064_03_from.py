# 出处: 《NVIDIA Jetson AI硬件开发实战：进阶篇》第3章 目标检测YOLO · 印刷第064页 (PDF第74页)
# 上下文: 代码： ／ 除了命令方式进行模型转换外，也可以使用编码方式导出TensorRT 模型，可参考如下

# PyTorch模型转换为TensorRT模型
from ultralytics import YOLO

# YOLOv8模型转换为TensorRT模型
model = YOLO("yolov8n.pt")

# 导出TensorRT格式模型，FP16 精度，输入尺寸为320×320像素，TensorRT工作空间为2GB
model.export(
    format="engine", half=True,
    imgsz=320, workspace=2048)
