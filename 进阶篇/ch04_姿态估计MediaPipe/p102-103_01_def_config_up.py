# 出处: 《NVIDIA Jetson AI硬件开发实战：进阶篇》第4章 姿态估计MediaPipe · 印刷第102-103页 (PDF第112页, PDF第113页)
# 上下文: 当然，若希望能够在使用过程中切换检测对象，就需要用到下面这个函数。 ／ 当检测到目标后，通过以下函数对其构建三维模型，并在画面中进行展示。

def config_up(mpobjectron, model_index, staticMode=False, maxObjects=5, minDetectionCon=0.5, minTrackingCon=0.99):
    """
    配置并切换Objectron模型
    :param mpobjectron: 当前的Objectron模型对象
    :param model_index: 当前的模型索引
    :param staticMode: 是否为静态模式
    :param maxObjects: 最大检测物体数量
    :param minDetectionCon: 最小检测置信度
    :param minTrackingCon: 最小追踪置信度
    :return: 返回更新后的Objectron模型、模型名称和下一个模型索引
    """
    # 循环切换模型索引
    model_index = (model_index + 1) % len(MODEL_NAMES)  # 使用取模操作循环选择模型
    mpobjectron, model_name = init_objectron(
        staticMode, maxObjects, minDetectionCon, minTrackingCon, model_index)
    return mpobjectron, model_name, model_index
