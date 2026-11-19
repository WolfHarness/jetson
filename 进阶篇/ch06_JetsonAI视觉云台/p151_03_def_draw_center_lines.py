# 出处: 《NVIDIA Jetson AI硬件开发实战：进阶篇》第6章 JetsonAI视觉云台 · 印刷第151页 (PDF第161页)
# 上下文: 为了能更好地辨认被检测目标在屏幕中的位置，使用以下函数绘制屏幕中心线。 ／ 以上PID 参数仅供参考。

def draw_center_lines(self, frame):
    """
    在图像上绘制水平和垂直的中心线
    :param frame: 输入的图像帧
    :return: 绘制了中心线的图像帧
    """
    height, width, _ = frame.shape
    cv2.line(frame, (width // 2, 0), (width // 2, height), (255, 0, 0), 1)  # 垂直中心线
    cv2.line(frame, (0, height // 2), (width, height // 2), (255, 0, 0), 1)  # 水平中心线
    return frame
