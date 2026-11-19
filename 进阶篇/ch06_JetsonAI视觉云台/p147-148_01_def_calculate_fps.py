# 出处: 《NVIDIA Jetson AI硬件开发实战：进阶篇》第6章 JetsonAI视觉云台 · 印刷第147-148页 (PDF第157页, PDF第158页)
# 上下文: 其次，定义一个用于计算帧率的函数。 ／ 首先，导入YOLO 等必要的Pyhton 包。

# 定义一个函数用于计算帧率
def calculate_fps(prev_time, frame_times, index):
    # 获取当前时间
    current_time = time.time()
    # 记录当前帧的处理时间
    frame_times[index] = current_time - prev_time
    # 更新索引，若索引超出列表长度则从头开始
    index = (index + 1) % 10
    # 计算最近 10 帧的平均处理时间
    avg_time = sum(frame_times) / len(frame_times)
    # 计算平均帧率，若平均处理时间为 0 则帧率为 0
    fps = 1 / avg_time if avg_time > 0 else 0
    return current_time, fps, index
