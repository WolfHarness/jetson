# 出处: 《NVIDIA Jetson AI硬件开发实战：进阶篇》第3章 目标检测YOLO · 印刷第45-46页 (PDF第55页, PDF第56页)
# 上下文: 图像分类推理，只需要更改source 参数即可，可参考如下命令。 ／ 务（如rtsp://localhost:8554/stream）。或者，也可以将视频文件或

# 使用WebCam (/dev/video0)作为输入源
yolo predict classify source=0 show
# 使用CSI设备(RTSP服务)作为输入源
yolo predict classify source=rtsp://localhost:8554/stream show

# 使用视频文件作为输入源
yolo predict classify source=./stream.avi show
