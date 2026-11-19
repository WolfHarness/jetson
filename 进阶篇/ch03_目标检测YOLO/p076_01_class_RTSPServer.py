# 出处: 《NVIDIA Jetson AI硬件开发实战：进阶篇》第3章 目标检测YOLO · 印刷第076页 (PDF第86页)

class RTSPServer(GstRtspServer.RTSPServer):
    def __init__(self, camera_index=0, width=1280, height=720, fps=30):
        super(RTSPServer, self).__init__()
        self.set_service("8554")  # 设置 RTSP 服务器端口

        # 创建媒体工厂并配置管道
        self.setup_media_factory(camera_index, width, height, fps)
