# 出处: 《NVIDIA Jetson AI硬件开发实战：进阶篇》第3章 目标检测YOLO · 印刷第079页 (PDF第89页)
# 上下文: 问RTSP 服务。 ／ 在主函数中将RTSP 服务的URL 地址传入上述函数中，即可让YOLO 目标检测组件访

def main():
    model_path = "yolov8n.engine"             # 或"yolov8n.pt"
    rtsp_url = "rtsp://localhost:8554/stream" # RTSP流URL
    # 加载YOLO模型
    model = load_model(model_path)
    # 创建RTSP视频捕获对象
    cap = create_video_capture(rtsp_url)
    if not cap.isOpened():
        print("无法打开RTSP流")
        return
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
            print("无法读取帧，退出")
            break
    cap.release()
    cv2.destroyAllWindows()
