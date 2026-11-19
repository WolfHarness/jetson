# 出处: 《NVIDIA Jetson AI硬件开发实战：进阶篇》第3章 目标检测YOLO · 印刷第064页 (PDF第74页)
# 上下文: 假如将TensorRT 工作空间设为2GB，可以使用如下命令。 ／ 急任务（如紧急降落控制）。

# 导出模型精度为 FP16，设置输出图像尺寸为320×320像素，设置TensorRT工作空间为2GB
yolo export model=yolov8n.pt format=tensorrt device=0 half=True imgsz=320 workspace=2048
