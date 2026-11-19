# 出处: 《NVIDIA Jetson AI硬件开发实战：进阶篇》第3章 目标检测YOLO · 印刷第063页 (PDF第73页)
# 上下文: 如果想要将YOLO 的PyTorch 模型导出为指定精度的TensorRT 模型，可以参考如下命令。 ／ 意

# 导出模型精度为FP16
yolo export model=yolov8n.pt format=tensorrt half=True

# 导出模型精度为INT8
yolo export model=yolov8n.pt format=tensorrt int8=True
