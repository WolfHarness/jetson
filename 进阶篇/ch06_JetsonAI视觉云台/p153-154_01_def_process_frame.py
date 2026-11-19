# 出处: 《NVIDIA Jetson AI硬件开发实战：进阶篇》第6章 JetsonAI视觉云台 · 印刷第153-154页 (PDF第163页, PDF第164页)
# 上下文: 追踪目标等操作。 ／ 接下来，定义图像处理函数。在这一函数中，完成中心线绘制、目标检测、驱动舵机

def process_frame(self, frame):
    """
    处理输入的图像帧，包括绘制中心线、进行目标检测、绘制检测结果、计算目标偏移量并控制舵机追踪目标。

    :param frame: 输入的图像帧
    :return: 处理后的图像帧
    """
    # 在图像帧上绘制中心线
    frame = self.draw_center_lines(frame)
    # 使用加载的YOLO模型对图像帧进行目标检测
    results = self.model(frame)
    # 将检测结果绘制在图像帧上
    frame = results[0].plot()

    # 获取图像帧的高度、宽度和通道数
    height, width, _ = frame.shape
    # 计算屏幕的中心点坐标
    screen_center = (width // 2, height // 2)
    # 初始化目标的中心点坐标为 (0, 0)
    target_x, target_y = 0, 0

    # 遍历所有检测结果
    for result in results:
        # 获取检测结果中的边界框信息
        boxes = result.boxes
        # 遍历每个边界框
        for box in boxes:
            # 获取当前边界框对应的目标类别ID
            class_id = int(box.cls)
            # 获取当前边界框的左上角和右下角坐标
            x1, y1, x2, y2 = box.xyxy[0].cpu().numpy().astype(int)
            # 计算当前目标中心点的x坐标
            target_x = int((x1 + x2) / 2)
            # 计算当前目标中心点的y坐标
            target_y = int((y1 + y2) / 2)

            # 识别指定分类
            if class_id == self.class_id:
                # 在图像帧上绘制目标的中心点
                cv2.circle(frame, (target_x, target_y), 5, (0, 0, 255), -1)
                # 调用追踪函数，控制舵机追踪目标
                self.track_object((target_x, target_y), screen_center)
    # 在图像帧顶部绘制横幅，并显示目标的中心点坐标
    frame = self.draw_top_banner(frame, f"Target({target_x}, {target_y})")

    return frame
