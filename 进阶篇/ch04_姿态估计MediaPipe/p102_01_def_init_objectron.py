# 出处: 《NVIDIA Jetson AI硬件开发实战：进阶篇》第4章 姿态估计MediaPipe · 印刷第102页 (PDF第112页)

def init_objectron(staticMode=False, maxObjects=5, minDetectionCon=0.5, minTrackingCon=0.99, model_index=0):
    """
    初始化Objectron模型
    :param staticMode: 是否为静态模式（如果为True，则模型只检测静态物体）
    :param maxObjects: 最大检测的物体数量
    :param minDetectionCon: 最小检测置信度，值越大检测越严格
    :param minTrackingCon: 最小追踪置信度，值越大追踪越稳定
    :param model_index: 模型索引，决定使用的Objectron模型（0：Shoe, 1：Chair, 2：Cup, 3：Camera）
    :return: 返回初始化的Objectron模型和所选模型的名称
    """
    model_name = MODEL_NAMES[model_index]  # 根据索引获取模型名称
    mpobjectron = mp_objectron.Objectron(
        staticMode, maxObjects, minDetectionCon, minTrackingCon, model_name) # 创建Objectron对象
    return mpobjectron, model_name
