# 出处: 《NVIDIA Jetson AI硬件开发实战：进阶篇》第3章 目标检测YOLO · 印刷第066页 (PDF第76页)
# 上下文: 测的耗时，最终计算得出平均推理耗时及帧率。 ／ 为了保证对比效果，这里使用YOLO 模型做目标检测任务，并统计单张图片做目标检

# 加载YOLOv8n PyTorch模型
model_pt = YOLO('yolov8n.pt', task='detect')

# 测试PyTorch推理时间
pt_inference_times = []
for image in images:
    pt_start_time = time.time()  # PyTorch开始时间
    results = model_pt.predict(source=image, verbose=False)
    pt_end_time = time.time()    # PyTorch结束时间
    pt_inference_times.append(pt_end_time - pt_start_time)  # 记录时间
