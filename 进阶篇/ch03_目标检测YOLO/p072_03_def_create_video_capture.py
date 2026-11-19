# 出处: 《NVIDIA Jetson AI硬件开发实战：进阶篇》第3章 目标检测YOLO · 印刷第072页 (PDF第82页)
# 上下文: 可以直接使用OpenCV 启动设备。 ／ 可以使用WebCam 或CSI 摄像头，这两种设备在使用时会有所不同。如果要使用WebCam，

# 使用WebCam（USB摄像头）
def create_video_capture(device_index):
    """创建视频捕获对象"""
    cap = cv2.VideoCapture(device_index)
    return cap
