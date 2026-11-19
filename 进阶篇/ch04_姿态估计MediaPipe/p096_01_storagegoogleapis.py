# 出处: 《NVIDIA Jetson AI硬件开发实战：进阶篇》第4章 姿态估计MediaPipe · 印刷第096页 (PDF第106页)
# 上下文: 1/face_landmarker.task）下载该文件。 ／ 官网（https://storage.googleapis.com/mediapipe-mode

def setup_face_landmarker():
    """
    设置面部标记器
    """
    options = FaceLandmarkerOptions(
        base_options=BaseOptions('face_landmarker.task'), # 模型文件路径
        running_mode=VisionRunningMode.LIVE_STREAM,       # 使用实时流模式
        result_callback=process_face_landmarks            # 设置回调函数
    )

    # 创建并返回FaceLandmarker对象
    return FaceLandmarker.create_from_options(options)
