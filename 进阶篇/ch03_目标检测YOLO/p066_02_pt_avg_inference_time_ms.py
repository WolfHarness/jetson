# 出处: 《NVIDIA Jetson AI硬件开发实战：进阶篇》第3章 目标检测YOLO · 印刷第066页 (PDF第76页)
# 上下文: YOLO 目标检测推理耗时通常在毫秒级，这里需要进行时间单位转换。 ／ 测的耗时，最终计算得出平均推理耗时及帧率。

# 计算PyTorch平均推理时间和帧率
pt_avg_inference_time_ms = sum(pt_inference_times) / len(pt_inference_times) * 1000  # 换算为毫秒
pt_avg_inference_time = round(pt_avg_inference_time_ms, 2)  # 四舍五入
pt_fps = 1 / (pt_avg_inference_time_ms / 1000)              # 计算帧率

print(f"================================================")
print(f" PyTorch 模型平均推理时间: {pt_avg_inference_time:.2f} ms, {round(pt_fps)} FPS")
print(f"================================================")
