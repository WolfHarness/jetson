# 出处: 《NVIDIA Jetson AI硬件开发实战：进阶篇》第3章 目标检测YOLO · 印刷第048页 (PDF第58页)
# 上下文: 计推理。 ／ 将Jetson 预装的DeepStream 视频作为姿态估计推理的素材，使用如下命令进行姿态估

yolo predict pose model=yolov8n-pose.pt
source=/opt/nvidia/deepstream/deepstream/samples/streams/sample_walk.mov show
