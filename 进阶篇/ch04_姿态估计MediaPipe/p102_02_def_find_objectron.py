# 出处: 《NVIDIA Jetson AI硬件开发实战：进阶篇》第4章 姿态估计MediaPipe · 印刷第102页 (PDF第112页)
# 上下文: 当检测到目标后，通过以下函数对其构建三维模型，并在画面中进行展示。 ／ 初始化Objectron 对象的同时，根据索引返回当前检测目标的名称。

def find_objectron(mpobjectron, frame, model_name='Shoe'):
    """
    查找并绘制Objectron对象
    :param mpobjectron: 初始化后的Objectron对象
    :param frame: 输入的图像帧
    :param model_name: 当前使用的模型名称
    :return: 返回绘制了目标对象的图像帧
    """
    # 在图像上显示当前使用的模型名称，位置调整在帧率信息下方
    cv.putText(frame, model_name, (20, 60),
            cv.FONT_HERSHEY_SIMPLEX, 0.9, (0, 0, 255), 2)

    img_RGB = cv.cvtColor(frame, cv.COLOR_BGR2RGB)  # 将图像从BGR转换为RGB格式
    results = mpobjectron.process(img_RGB)          # 处理图像并检测物体

    if results.detected_objects:                    # 如果检测到物体
        for id, detection in enumerate(results.detected_objects):  # 遍历检测到的每一个物体
            # 绘制物体的2D特征点和3D坐标轴
            mp_drawing.draw_landmarks(
                frame, detection.landmarks_2d, mp_objectron.BOX_CONNECTIONS)
            mp_drawing.draw_axis(frame, detection.rotation, detection.translation)
    return frame
