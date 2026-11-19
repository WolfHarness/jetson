# 出处: 《NVIDIA Jetson AI硬件开发实战：进阶篇》第3章 目标检测YOLO · 印刷第064页 (PDF第74页)
# 上下文: 控制输出图像尺寸，可使用如下命令。 ／ 输入尺寸可能会导致目标检测精度下降。

# 导出模型精度为FP16，设置输出图像尺寸为320×320像素
yolo export model=yolov8n.pt format=tensorrt half=True imgsz=320
