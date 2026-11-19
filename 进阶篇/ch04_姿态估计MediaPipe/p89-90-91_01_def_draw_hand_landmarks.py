# 出处: 《NVIDIA Jetson AI硬件开发实战：进阶篇》第4章 姿态估计MediaPipe · 印刷第89-90-91页 (PDF第99页, PDF第100页, PDF第101页)
# 上下文: 支持使用多种颜色进行标识。 ／ 通过draw_hand_landmarks 函数，可以对手势进行关键点标注、关键点线段连接，并

def draw_hand_landmarks(image, detection_result):
    """
    在图像上绘制手部关键点和手势文本，文本带有底色衬托。

    参数:
        image: 输入图像
        detection_result: Mediapipe 检测结果对象
    """

    mp_hands = mp.solutions.hands
    mp_drawing = mp.solutions.drawing_utils
    mp_drawing_styles = mp.solutions.drawing_styles

    for idx, hand_landmarks in enumerate(detection_result.hand_landmarks):
        handedness = detection_result.handedness[idx]

        # 绘制关键点
        hand_landmarks_proto = landmark_pb2.NormalizedLandmarkList()
        hand_landmarks_proto.landmark.extend([
            landmark_pb2.NormalizedLandmark(
                x=landmark.x, y=landmark.y, z=landmark.z)
            for landmark in hand_landmarks
        ])

        mp_drawing.draw_landmarks(
            image,
            hand_landmarks_proto,
            mp_hands.HAND_CONNECTIONS,
mp_drawing_styles.get_default_hand_landmarks_style(),
mp_drawing_styles.get_default_hand_connections_style(),
        )

        # 绘制带底色衬托的手势文本
        height, width, _ = image.shape
        x_coordinates = [landmark.x for landmark in hand_landmarks]
        y_coordinates = [landmark.y for landmark in hand_landmarks]
        text_x = int(min(x_coordinates) * width)
        text_y = int(min(y_coordinates) * height) - MARGIN

        # 绘制底色（矩形）
        text_size = cv2.getTextSize(
            f"{handedness[0].category_name}", cv2.FONT_HERSHEY_DUPLEX, FONT_SIZE, FONT_THICKNESS)[0]
        background_rect = (
            text_x, text_y - text_size[1] - MARGIN, text_size[0] + 2 * MARGIN, text_size[1] + 2 * MARGIN)
        cv2.rectangle(image, (background_rect[0], background_rect[1]), (
            background_rect[0] + background_rect[2], background_rect[1] + background_rect[3]), BACKGROUND_COLOR, -1)

        # 在矩形上绘制文本
        cv2.putText(image, f"{handedness[0].category_name}",
                (text_x, text_y), cv2.FONT_HERSHEY_DUPLEX,
                FONT_SIZE, HANDEDNESS_TEXT_COLOR, FONT_THICKNESS,
                cv2.LINE_AA)
