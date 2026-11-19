# 出处: 《NVIDIA Jetson AI硬件开发实战：进阶篇》第3章 目标检测YOLO · 印刷第057页 (PDF第67页)
# 上下文: 启动YOLO 模型训练任务，参考如下命令。 ／ 构建数据源文件data.yaml，格式如下：

yolo train data=data.yaml model=yolov8n.yaml epochs=100 batch=16 imgsz=640 device=0
