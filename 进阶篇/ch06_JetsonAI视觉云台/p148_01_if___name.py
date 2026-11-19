# 出处: 《NVIDIA Jetson AI硬件开发实战：进阶篇》第6章 JetsonAI视觉云台 · 印刷第148页 (PDF第158页)
# 上下文: 再次，加载YOLO 模型，打开摄像头并做相应配置。 ／ 上述帧率计算方法较为简单，读者可根据自己的需要进行调整。

if __name__ == "__main__":
    # 加载 YOLO 模型，指定模型文件和检测任务
    model = YOLO('best.pt', task='detect')
    # 打开摄像头
    cap = cv2.VideoCapture(0)
    # 设置摄像头分辨率
    cap.set(cv2.CAP_PROP_FRAME_WIDTH, 640)
    cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 480)
