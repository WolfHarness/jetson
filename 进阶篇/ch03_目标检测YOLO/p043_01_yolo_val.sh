# 出处: 《NVIDIA Jetson AI硬件开发实战：进阶篇》第3章 目标检测YOLO · 印刷第043页 (PDF第53页)
# 上下文: 完成模型训练后，可以参考以下命令对模型进行验证： ／ （3）验证模型

yolo val model=yolov8n.pt data=coco8.yaml batch=1 imgsz=640
