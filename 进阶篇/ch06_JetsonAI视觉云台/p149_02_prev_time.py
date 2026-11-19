# 出处: 《NVIDIA Jetson AI硬件开发实战：进阶篇》第6章 JetsonAI视觉云台 · 印刷第149页 (PDF第159页)
# 上下文: 最后，计算帧率并将帧率绘制在图像右上角。 ／ 这里开始使用YOLO 模型进行目标识别，并将识别结果回传回来。

# 调用函数计算帧率
prev_time, fps, index = calculate_fps(prev_time, frame_times, index)

# 已处理的帧数加1
frame_count += 1

# 在处理后的图像帧上显示帧率信息
cv2.putText(processed_frame, f"FPS: {fps:.2f}", (frame.shape[1] - 140, 30), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 0, 255), 2)
# 显示处理后的图像帧
cv2.imshow('Camera Object Detection', processed_frame)

# 等待用户按键，延迟1ms
if cv2.waitKey(1) & 0xFF == ord('q'):
    # 若用户按下'q'键，跳出循环
    break

# 释放摄像头资源
cap.release()
# 关闭所有OpenCV窗口
cv2.destroyAllWindows()
