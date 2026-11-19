# 出处: 《NVIDIA Jetson AI硬件开发实战：进阶篇》第3章 目标检测YOLO · 印刷第067页 (PDF第77页)
# 上下文: 参考TensorRT FP32 模型测试代码，这里仅给出关键改动点，代码如下： ／ 640 像素降至320×320 像素。

# 加载YOLOv8n TensorRT FP16引擎模型
model_trt = YOLO('yolov8n-fp16.engine', task='detect')
