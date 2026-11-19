# 出处: 《NVIDIA Jetson AI硬件开发实战：进阶篇》第4章 姿态估计MediaPipe · 印刷第88-89页 (PDF第98页, PDF第99页)
# 上下文: 势的文本输出到日志。 ／ GestureRecognizer 对象。以下是部分print_result 函数代码，作用是计算帧率，并将识别手

def print_result(result: GestureRecognizerResult, output_image: mp.Image, timestamp_ms: int):  # type: ignore
    """
    回调函数，用于处理手势识别结果。
    """
    global FPS, COUNTER, START_TIME, DETECTION_RESULT, gesture_text

    fps_avg_frame_count = 10

    # 计算帧率
    if COUNTER % fps_avg_frame_count == 0:
        FPS = fps_avg_frame_count / (time.time() - START_TIME)
        START_TIME = time.time()

    DETECTION_RESULT = result
    COUNTER += 1

    # 提取用于显示的手势文本
    gesture_text = get_gesture(result)

    # 输出手势识别结果
    print("Gesture Recognition Result (Timestamp: {} ms):".format(timestamp_ms))
    print(gesture_text)

    # 显示手的属性
    if result and result.handedness:
        for hand in result.handedness[0]:  # Assuming only one hand per frame
            print("  Hand: {}, Score: {:.2f}".format(
                hand.category_name, hand.score))
    else:
        print("No hand detected.")

    # 输出手部关键点
    if result and result.hand_landmarks:
        print("Hand Landmarks (first 5 points):")
        for i, landmark in enumerate(result.hand_landmarks[0][:5]):
            print(f"  Landmark {i+1}: x={landmark.x:.4f}, y={landmark.y:.4f}, z={landmark.z:.4f}")

    # 输出手部3D关键点
    if result and result.hand_world_landmarks:
        print("Hand World Landmarks (first 5 points):")
        for i, landmark in enumerate(result.hand_world_landmarks[0][:5]):
            print(f"  Landmark {i+1}: x={landmark.x:.4f}, y={landmark.y:.4f}, z={landmark.z:.4f}")

    print("="*50)
