# 出处: 《NVIDIA Jetson AI硬件开发实战：进阶篇》第4章 姿态估计MediaPipe · 印刷第83-84页 (PDF第93页, PDF第94页)
# 上下文: 和最小跟踪置信度，然后使用MediaPiple 自带的绘制工具绘制手部关键点。 ／ 其次，导入MediaPipe 手部跟踪模块，并初始化手部模型，为其设定最小检

# 导入 MediaPipe 库中的解决方案模块
mp_hands = mp.solutions.hands     # 访问MediaPipe的hands模块，hands模块用于手部追踪

# 创建 Hands 对象，使用手部追踪功能
hands = mp_hands.Hands(
    min_detection_confidence=0.5, # 设置最小检测置信度，表示模型在检测到手部时需要达到的置信度阈值
    min_tracking_confidence=0.5   # 设置最小跟踪置信度，表示模型在手部被检测到后持续追踪的置信度阈值
)

# 初始化绘制工具
mp_drawing = mp.solutions.drawing_utils
# 绘制手部关键点
def process_frame(frame):
    # 转换颜色格式为RGB
    image = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    image.flags.writeable = False

    # 获取手部标记
    results = hands.process(image)

    # 转换回BGR格式用于OpenCV显示
    image.flags.writeable = True
    image = cv2.cvtColor(image, cv2.COLOR_RGB2BGR)

    # 如果检测到手部，绘制关键点和连接线
    if results.multi_hand_landmarks:
        for landmarks in results.multi_hand_landmarks:
            mp_drawing.draw_landmarks(image, landmarks, mp_hands.HAND_CONNECTIONS)

    return image
