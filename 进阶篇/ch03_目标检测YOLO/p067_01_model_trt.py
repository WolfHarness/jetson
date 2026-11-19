# 出处: 《NVIDIA Jetson AI硬件开发实战：进阶篇》第3章 目标检测YOLO · 印刷第067页 (PDF第77页)

# 加载YOLOv8n TensorRT FP32引擎模型
model_trt = YOLO('yolov8n-fp32.engine', task='detect')

# 测试TensorRT推理时间
trt_inference_times = []
for image in images:
    trt_start_time = time.time()  # TensorRT开始时间
    results = model_trt.predict(source=image, verbose=False)
    trt_end_time = time.time()    # TensorRT结束时间
    trt_inference_times.append(trt_end_time - trt_start_time)         # 记录时间

# 计算TensorRT平均推理时间和帧率
fp32_trt_avg_inference_time_ms = sum(trt_inference_times) / len(trt_inference_times) * 1000                 # 换算为毫秒
fp32_trt_avg_inference_time = round(fp32_trt_avg_inference_time_ms, 2)  # 四舍五入
fp32_trt_fps = 1 / (fp32_trt_avg_inference_time_ms / 1000)            # 计算帧率

print(f"================================================")
print(f"  TensorRT 模型平均推理时间: {fp32_trt_avg_inference_time:.2f} ms，{round(fp32_trt_fps)} FPS")
print(f"================================================")
