# 出处: 《NVIDIA Jetson AI硬件开发实战：进阶篇》第3章 目标检测YOLO · 印刷第056页 (PDF第66页)
# 上下文: 训练好的模型可以用于推理，参考使用如下命令。 ／ 6. 推理应用

yolo detect predict model=runs/train/exp/weights/best.pt source=dataset/test/images imgsz=640
