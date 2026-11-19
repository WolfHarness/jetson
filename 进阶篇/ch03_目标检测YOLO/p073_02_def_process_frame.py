# 出处: 《NVIDIA Jetson AI硬件开发实战：进阶篇》第3章 目标检测YOLO · 印刷第073页 (PDF第83页)
# 上下文: 接下来构建用于YOLO 推理并可视化展示的函数。 ／ 3. 实时推理

def process_frame(frame, model):
    """处理帧，运行YOLO推理并可视化结果"""
    results = model(frame)
    annotated_frame = results[0].plot()
    return annotated_frame, results
