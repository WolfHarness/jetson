# 出处: 《NVIDIA Jetson AI硬件开发实战：进阶篇》第4章 姿态估计MediaPipe · 印刷第092页 (PDF第102页)
# 上下文: 定动作进行识别。 ／ 完成上述函数编写后，下面进行整合。这里使用摄像头作为图像数据来源，对手势特

def main():
    """
    主函数，运行手势识别应用。
    """
    MODEL_PATH = "gesture_recognizer.task"
    recognizer = initialize_recognizer(MODEL_PATH)
    cap = cv2.VideoCapture(0)

    try:
        while cap.isOpened():
            success, frame = cap.read()
            if not success:
                print("Error: Could not open webcam.")
                break

            timestamp_ms = int(time.time() * 1000)
            processed_frame = process_frame(frame, recognizer, timestamp_ms)

            cv2.imshow("Gesture Recognition", processed_frame)

            if cv2.waitKey(5) & 0xFF == 27:
                break
    finally:
        cap.release()
        cv2.destroyAllWindows()

if __name__ == "__main__":
    main()
