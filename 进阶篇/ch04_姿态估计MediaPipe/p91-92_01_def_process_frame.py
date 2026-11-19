# 出处: 《NVIDIA Jetson AI硬件开发实战：进阶篇》第4章 姿态估计MediaPipe · 印刷第91-92页 (PDF第101页, PDF第102页)
# 上下文: 现在，构建图像处理函数process_frame，用于实时视频手势识别。

def process_frame(frame, recognizer, timestamp_ms):
    """
    处理单帧视频以进行手势识别。
    :param frame: 来自摄像头的输入帧
    :param recognizer: GestureRecognizer 对象
    :param timestamp_ms: 当前时间戳（毫秒）
    :return: 处理后的帧
    """
    global gesture_text, FPS
    # 可视化参数
    row_size = 50     # 像素
    left_margin = 24  # 像素

    # 将帧转换为RGB
    frame_rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)

    # 将帧转换为MediaPipe Image对象
    mp_image = mp.Image(
        image_format=mp.ImageFormat.SRGB,
        data=frame_rgb
    )

    # 发送图像进行手势识别
    recognizer.recognize_async(mp_image, timestamp_ms)

    # 计算帧率文本的大小
    fps_text = 'FPS = {:.1f}'.format(FPS)
    fps_text_size = cv2.getTextSize(
        fps_text, cv2.FONT_HERSHEY_DUPLEX, FONT_SIZE, FONT_THICKNESS)[0]

    # 计算手势文本的大小
    gesture_text_size = cv2.getTextSize(
        gesture_text, cv2.FONT_HERSHEY_DUPLEX, FONT_SIZE, FONT_THICKNESS)[0]

    # 总高度 = 帧率文本高度 + 手势文本高度 + 两者之间的间距
    total_height = fps_text_size[1] + gesture_text_size[1] + 30  # 30是间距

    # 背景矩形的位置和大小
    background_rect = (left_margin - 10, row_size - fps_text_size[1] - 10,
                    max(fps_text_size[0], gesture_text_size[0]) + 2 * 10, total_height + 2 * 10)

    # 绘制背景矩形
    cv2.rectangle(frame,
                (background_rect[0], background_rect[1]),
                (background_rect[0] + background_rect[2],
                    background_rect[1] + background_rect[3]),
                (0, 0, 0), -1)  # 黑色背景

    # 绘制帧率文本
    cv2.putText(frame, fps_text, (left_margin, row_size),
                cv2.FONT_HERSHEY_DUPLEX,
                FONT_SIZE, HANDEDNESS_TEXT_COLOR, FONT_THICKNESS, cv2.LINE_AA)

    # 绘制手势文本
    cv2.putText(frame, gesture_text, (left_margin, row_size + fps_text_size[1] + 20),
                cv2.FONT_HERSHEY_DUPLEX,
                FONT_SIZE, HANDEDNESS_TEXT_COLOR, FONT_THICKNESS, cv2.LINE_AA)

    # 如果检测到手，绘制手部关键点
    if DETECTION_RESULT and DETECTION_RESULT.hand_landmarks:
        draw_hand_landmarks(frame, DETECTION_RESULT)

    return frame
