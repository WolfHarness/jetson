# 出处: 《NVIDIA Jetson AI硬件开发实战：进阶篇》第3章 目标检测YOLO · 印刷第077页 (PDF第87页)

if __name__ == '__main__':
    camera_index = 0 # 默认摄像头
    width = 1280     # 视频宽度
    height = 720     # 视频高度
    fps = 30         # 视频帧率

    # 创建RTSP服务器并启动
    server = RTSPServer(camera_index, width, height, fps)
    server.attach()

    # 显示服务器地址信息
    local_ip = get_local_ip()                 # 获取内网IP地址
    public_ip = get_public_ip()               # 获取公网IP地址
    print(f"RTSP server is running at:")
    print(f"rtsp://localhost:8554/stream")    # 显示localhost地址
    print(f"rtsp://{local_ip}:8554/stream")   # 显示内网地址
    print(f"rtsp://{public_ip}:8554/stream")  # 显示公网地址
    GLib.MainLoop().run()                     # 启动GLib主循环
