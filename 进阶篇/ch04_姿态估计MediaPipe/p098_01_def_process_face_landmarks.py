# 出处: 《NVIDIA Jetson AI硬件开发实战：进阶篇》第4章 姿态估计MediaPipe · 印刷第098页 (PDF第108页)
# 上下文: 像画面实时展示。 ／ 完成上述操作后，就可以把表情识别结果以及帧率计算结果写入全局变量中，以便图

def process_face_landmarks(result: FaceLandmarkerResult, output_image: mp.Image, timestamp_ms: int):  # type: ignore
    """
    处理面部标记器检测结果，并计算帧率

    参数:
    result -- 面部标记器的检测结果
    output_image -- 输出的图像
    timestamp_ms -- 当前的时间戳（毫秒）
    """
    global FPS, COUNTER, START_TIME, DETECTION_RESULT

    # 计算帧率
    if COUNTER % fps_avg_frame_count == 0:
        FPS = fps_avg_frame_count / (time.time() - START_TIME)
        START_TIME = time.time()

    DETECTION_RESULT = result
    COUNTER += 1
