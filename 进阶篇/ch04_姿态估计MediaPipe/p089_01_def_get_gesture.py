# 出处: 《NVIDIA Jetson AI硬件开发实战：进阶篇》第4章 姿态估计MediaPipe · 印刷第089页 (PDF第99页)
# 上下文: 对象中提取手势文本信息，以下是该函数的实现代码。 ／ 在上述函数实现过程中使用了get_gesture 函数。这个函数用于从GestureRecognizerR

def get_gesture(result: GestureRecognizerResult):  # type: ignore
    """
    从结果中提取手势信息。
    :param result: GestureRecognizerResult对象
    :return: 显示的手势文本
    """
    if result and result.gestures:
        for gesture in result.gestures[0]:
            return "Gesture: {}, Score: {:.2f}".format(gesture.category_name, gesture.score)
    return "No gesture detected."
