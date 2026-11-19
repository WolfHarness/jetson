# 出处: 《NVIDIA Jetson AI硬件开发实战：进阶篇》第3章 目标检测YOLO · 印刷第73-74页 (PDF第83页, PDF第84页)
# 上下文: 获得检测目标后，构建以下函数提取目标类别标签，并将其显示在屏幕左上角。 ／ 接下来构建用于YOLO 推理并可视化展示的函数。

def draw_labels(frame, results):
    """在图像上绘制目标标签"""
    offset_y = 30  # 文本起始的y坐标偏移量
    for result in results[0].boxes.data.tolist(): # 获取每个目标的结果
        x1, y1, x2, y2, conf, cls = result        # 解包每个目标的框坐标、置信度和类别
        label = results[0].names[int(cls)]        # 从结果中获取类别名称

        # 计算文本框的大小
        text_size = cv2.getTextSize(label, cv2.FONT_HERSHEY_SIMPLEX, 1, 2)[0]

        # 在文本上方绘制反色矩形背景
        cv2.rectangle(frame, (10, offset_y - text_size[1] - 10),
        (10 + text_size[0], offset_y + 10), (0, 0, 0), -1)
        cv2.putText(frame, label, (10, offset_y),
        cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2)

        # 更新y坐标偏移量以避免重叠
        offset_y += text_size[1] + 10  # 适当增加偏移量以留出空间
