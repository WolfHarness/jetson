# 出处: 《NVIDIA Jetson AI硬件开发实战：进阶篇》第3章 目标检测YOLO · 印刷第056页 (PDF第66页)
# 上下文: 训练完成后，可以使用以下命令评估模型在验证集上的表现。 ／ 4. 模型评估

yolo val model=runs/train/exp/weights/best.pt data=data.yaml imgsz=640
