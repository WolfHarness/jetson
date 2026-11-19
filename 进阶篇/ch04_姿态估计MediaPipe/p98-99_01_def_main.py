# 出处: 《NVIDIA Jetson AI硬件开发实战：进阶篇》第4章 姿态估计MediaPipe · 印刷第98-99页 (PDF第108页, PDF第109页)
# 上下文: 人脸表情，并将识别结果输出到画面中。 ／ 至此，我们完成了必要的前置工作，可以将上述函数逐一整合，通过摄像头逐帧识别

def main():
    """
    主函数，执行面部表情识别任务
    """
    # 初始化FaceLandmarker对象
    with setup_face_landmarker() as landmarker:
        # 初始化OpenCV VideoCapture，捕获摄像头视频流
        cap = cv2.VideoCapture(0)
        if not cap.isOpened():
            print("Error: Could not open webcam.")
            exit()

        while True:
            # 从摄像头捕获一帧图像
            ret, frame = cap.read()
            if not ret:
                print("Error: Failed to capture image.")
                break

            # 将图像转换为RGB格式，因为MediaPipe使用的是RGB格式
            rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)

            # 将OpenCV图像转换为MediaPipe图像
            mp_image = mp.Image(
                image_format=mp.ImageFormat.SRGB, data=rgb_frame)

            # 获取当前时间戳（毫秒）
            timestamp_ms = int(cv2.getTickCount() /
                            cv2.getTickFrequency() * 1000)

            # 异步检测面部关键点
            landmarker.detect_async(mp_image, timestamp_ms)

            # 可视化：在OpenCV窗口显示捕获到的图像
            if DETECTION_RESULT:
                annotated_image = draw_landmarks_on_image(
                    frame, DETECTION_RESULT)
            else:
                annotated_image = frame

            # 在图像上显示帧率
            cv2.putText(annotated_image, f"FPS: {FPS:.2f}", (text_left_margin, fps_text_vertical_position),
                        cv2.FONT_HERSHEY_SIMPLEX, font_size, default_text_color, font_thickness)

            # 显示结果
            cv2.imshow("Face Expression Recognition", annotated_image)

            # 按下'q'键退出
            if cv2.waitKey(1) & 0xFF == ord('q'):
                break

        cap.release()
        cv2.destroyAllWindows()

if __name__ == "__main__":
    main()
