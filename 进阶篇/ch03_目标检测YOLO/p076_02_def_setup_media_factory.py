# 出处: 《NVIDIA Jetson AI硬件开发实战：进阶篇》第3章 目标检测YOLO · 印刷第076页 (PDF第86页)
# 上下文: 在RTSPServer 类中定义媒体工厂模式和GStreamer 管道。 ／ 3. 设置媒体工厂和GStreamer 管道

def setup_media_factory(self, camera_index, width, height, fps):
    """设置媒体工厂模式和GStreamer管道"""
    factory = GstRtspServer.RTSPMediaFactory()
    launch_string = f'nvarguscamerasrc\camera-index={camera_index} ' \
                    f'! video/x-raw(memory:NVMM), width={width}, height={height}, ' \
                    f'framerate={fps}/1 ! nvv4l2h264enc ! \ rtph264pay name=pay0 pt=96'
    factory.set_launch(launch_string)
    factory.set_shared(True)

    # 添加媒体工厂到服务器
    self.get_mount_points().add_factory("/stream", factory)
