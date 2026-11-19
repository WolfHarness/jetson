# 出处: 《NVIDIA Jetson AI硬件开发实战：进阶篇》第6章 JetsonAI视觉云台 · 印刷第154页 (PDF第164页)
# 上下文: 追踪。 ／ 最后，启动摄像头，初始化舵机控制器，并创建目标检测类实例，完成二维云台目标

if __name__ == "__main__":

    cap = cv2.VideoCapture(0)               # 打开摄像头
    cap.set(cv2.CAP_PROP_FRAME_WIDTH, 640)  # 设置摄像头宽度
    cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 480) # 设置摄像头高度

    # 创建舵机控制器实例，指定舵机引脚和角度范围
    servo_controller = ServoController(
        servo_pin_x=15,
        servo_pin_y=14,
        servo_max_x=160,
        servo_max_y=160,
        servo_min_x=20,
        servo_min_y=20
    )
    # 创建对象检测器实例，指定模型路径和舵机控制器
    detector = ObjectDetector(cap, servo_controller=servo_controller)

    while cap.isOpened():
        ret, frame = cap.read()
        if not ret:
            print("Error: Failed to capture image.")
            break

        # 处理捕获的图像帧
        processed_frame = detector.process_frame(frame)
        # 显示处理后的图像帧
        cv2.imshow('Camera Object Detection', processed_frame)

        # 等待用户按键，延迟1 ms
        if cv2.waitKey(1) & 0xFF == ord('q'):
            # 如果用户按下'q'键，跳出循环
            break

    # 释放摄像头资源
    cap.release()
    # 关闭所有OpenCV窗口
    cv2.destroyAllWindows()
