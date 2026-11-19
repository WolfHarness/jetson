# 出处: 《NVIDIA Jetson AI硬件开发实战：进阶篇》第4章 姿态估计MediaPipe · 印刷第97-98页 (PDF第107页, PDF第108页)
# 上下文: 下面，将面部关键点标记在图像画面上，构建面部关键点网格，并进行表情分析。 ／ 以根据眼睛等其他关键点的相对坐标来更精准地判断表情。

def draw_landmarks_on_image(rgb_image, detection_result):
    """
    在图像上绘制面部关键点，并进行表情分析

    参数:
    rgb_image -- 输入的RGB图像
    detection_result -- 面部检测结果

    返回:
    annotated_image -- 绘制了面部关键点并标注表情的图像
    """
    annotated_image = np.copy(rgb_image)

    for face_landmarks in detection_result.face_landmarks:
        face_landmarks_proto = landmark_pb2.NormalizedLandmarkList()
        face_landmarks_proto.landmark.extend([
            landmark_pb2.NormalizedLandmark(x=landmark.x, y=landmark.y, z=landmark.z) for landmark in face_landmarks
        ])

        solutions.drawing_utils.draw_landmarks(
            image=annotated_image,
            landmark_list=face_landmarks_proto,
            connections=mp.solutions.face_mesh.FACEMESH_TESSELATION,
            landmark_drawing_spec=None,
            connection_drawing_spec=mp.solutions.drawing_styles
            .get_default_face_mesh_tesselation_style())
        solutions.drawing_utils.draw_landmarks(
            image=annotated_image,
            landmark_list=face_landmarks_proto,
            connections=mp.solutions.face_mesh.FACEMESH_CONTOURS,
            landmark_drawing_spec=None,
            connection_drawing_spec=mp.solutions.drawing_styles
            .get_default_face_mesh_contours_style())
        solutions.drawing_utils.draw_landmarks(
            image=annotated_image,
            landmark_list=face_landmarks_proto,
            connections=mp.solutions.face_mesh.FACEMESH_IRISES,
            landmark_drawing_spec=None,
            connection_drawing_spec=mp.solutions.drawing_styles
            .get_default_face_mesh_iris_connections_style())

        expression = classify_expression(face_landmarks)
        cv2.putText(annotated_image, expression, (text_left_margin, text_vertical_position),
                    cv2.FONT_HERSHEY_SIMPLEX, font_size, text_face_expression_color, font_thickness)

    return annotated_image
