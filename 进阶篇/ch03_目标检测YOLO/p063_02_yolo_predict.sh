# 出处: 《NVIDIA Jetson AI硬件开发实战：进阶篇》第3章 目标检测YOLO · 印刷第063页 (PDF第73页)
# 上下文: 指定输出FP16 或INT8 精度后，使用YOLO 做预测或验证时需要显式明确精度。 ／  INT8：通过 int8=True 指定导出为INT8，通常需要量

# 预测
yolo predict task=detect model=yolov8n.engine imgsz=640 half
# 验证
yolo val task=detect model=yolov8n.engine imgsz=640 data=coco.yaml half
