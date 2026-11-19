# 出处: 《NVIDIA Jetson AI硬件开发实战：进阶篇》第4章 姿态估计MediaPipe · 印刷第87-88页 (PDF第97页, PDF第98页)
# 上下文: 可以使用自己训练好的模型来进行特定的手势识别。 ／ 接下来是初始化手势模型识别工作。这里加载了gesture_recognizer.task 模型，读者也

def initialize_recognizer(model_path: str):
    """
    使用指定的模型路径初始化手势识别器。
    :param model_path: 手势识别模型的路径
    :return: 初始化后的GestureRecognizer对象
    """
    # 引用MediaPipe的基础选项类，用于设置模型路径等基本配置
    BaseOptions = mp.tasks.BaseOptions

    # 引用MediaPipe的视觉任务运行模式，定义任务是实时流处理还是离线处理
    VisionRunningMode = mp.tasks.vision.RunningMode
    # 配置手势识别器的选项
    options = GestureRecognizerOptions(
        # 基础选项：包括模型路径设置
        base_options=BaseOptions(
        model_asset_path=model_path),

        # 设置运行模式为实时流处理（LIVE_STREAM），适合处理实时视频流
        running_mode=VisionRunningMode.LIVE_STREAM,

        # 设置结果回调函数，当手势识别器产生结果时会自动调用此函数
        result_callback=print_result
    )

    # 根据配置的选项创建并返回GestureRecognizer对象
    return GestureRecognizer.create_from_options(options)
