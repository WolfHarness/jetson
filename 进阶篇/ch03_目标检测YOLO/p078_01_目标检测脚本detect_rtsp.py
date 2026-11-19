# 出处: 《NVIDIA Jetson AI硬件开发实战：进阶篇》第3章 目标检测YOLO · 印刷第078页 (PDF第88页)
# 上下文: 视频流。 ／ 支持RTSP 服务的YOLO 目标检测脚本detect_rtsp.py。这里使用OpenCV 直接捕获RTSP

def create_video_capture(rtsp_url):
    """创建RTSP视频捕获对象"""
    cap = cv2.VideoCapture(rtsp_url)
    if not cap.isOpened():
        print(f"无法连接到 RTSP 流: {rtsp_url}")
    return cap
