# 出处: 《NVIDIA Jetson AI硬件开发实战：进阶篇》第4章 姿态估计MediaPipe · 印刷第084页 (PDF第94页)
# 上下文: 最后，我们来构建一个视频流，将画面一帧一帧地进行识别，并展示识别后的手势。

# 打开摄像头
cap = cv2.VideoCapture(0)

while cap.isOpened():
    ret, frame = cap.read()
    if not ret:
        continue

        # 绘制手部关键点
    processed_frame = process_frame(frame)

    # 显示图像
    cv2.imshow("Hand Tracking", image)

    # 按'q'键退出
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()
