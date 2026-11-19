# 出处: 《NVIDIA Jetson AI硬件开发实战：进阶篇》第6章 JetsonAI视觉云台 · 印刷第148-149页 (PDF第158页, PDF第159页)
# 上下文: 现在，打开摄像头，并记录当前帧处理时间。 ／ 接着，初始化用于计算帧率的变量。

# 检查摄像头是否成功打开，若打开则持续循环处理帧
while cap.isOpened():
    # 从摄像头读取一帧图像
    ret, frame = cap.read()
    # 若读取失败，输出错误信息并跳出循环
    if not ret:
        print("Error: Failed to capture image.")
        break
    # 记录当前帧开始处理的时间，用于后续计算帧率
    start_time = time.time()
