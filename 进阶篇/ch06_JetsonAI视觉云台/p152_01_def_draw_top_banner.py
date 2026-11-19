# 出处: 《NVIDIA Jetson AI硬件开发实战：进阶篇》第6章 JetsonAI视觉云台 · 印刷第152页 (PDF第162页)
# 上下文: 为了使字体便于识别，在屏幕上方绘制横幅条，作为字体展示时的底色。

def draw_top_banner(self, frame, text):
    """
    在图像顶部绘制横幅并显示文本
    :param frame: 输入的图像帧
    :param text: 要显示的文本
    :return: 绘制了横幅的图像帧
    """
    height, width, _ = frame.shape
    banner_height = 40
    cv2.rectangle(frame, (0, 0), (width, banner_height), (255, 255, 255), -1)  # 绘制横幅
    cv2.putText(frame, text, (10, 30), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 0, 0), 2)
        # 显示文本
    return frame
