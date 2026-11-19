# 出处: 《NVIDIA Jetson AI硬件开发实战：进阶篇》第3章 目标检测YOLO · 印刷第074页 (PDF第84页)
# 上下文: 接下来，构建主函数，设置好必要参数。 ／ 使用串口通信指挥小车前进或后退等。

def main():
    model_path = "yolov8n.engine"  # 或 "yolov8n.pt"
    device_index = 0               # 使用设备 "/dev/video0"

    # 加载YOLO模型
    model = load_model(model_path)
    # 创建视频捕获对象
    cap = create_video_capture(device_index)

    while cap.isOpened():
        success, frame = cap.read()
        if success:
            # 处理帧并获取结果
            annotated_frame, results = process_frame(frame, model)
            # 在图像上绘制目标标签
            draw_labels(annotated_frame, results)
            # 显示标注后的帧
            cv2.imshow("YOLOv8 Inference", annotated_frame)

            if cv2.waitKey(10) & 0xFF == ord("q"):
                break
        else:
            break

    cap.release()
    cv2.destroyAllWindows()

if __name__ == "__main__":
    main()
