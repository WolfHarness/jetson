# 出处: 《NVIDIA Jetson AI硬件开发实战：进阶篇》第3章 目标检测YOLO · 印刷第073页 (PDF第83页)

# 使用CSI摄像头

# 构建通道字符串
def build_pipeline(sensor_id):
    width = 720
    height = 640
    framerate = 30
    pipeline = (
        f"nvarguscamerasrc sensor-id={sensor_id} ! "
        f"video/x-raw(memory:NVMM), width={width},height={height}, format=(string)NV12,framerate=(fraction){framerate}/1 ! "
        "nvvidconv ! "
        "video/x-raw, format=(string)BGRx ! "
        "videoconvert ! "
        "appsink"
    )
    return pipeline

def create_video_capture(device_index):
    # 创建视频捕获对象
    cap = cv2.VideoCapture(
        build_pipeline(device_index),
        cv2.CAP_GSTREAMER)
    return cap
