# 出处: 《NVIDIA Jetson AI硬件开发实战：进阶篇》第6章 JetsonAI视觉云台 · 印刷第148页 (PDF第158页)
# 上下文: 接着，初始化用于计算帧率的变量。 ／ 有必要预先控制摄像头分辨率配置。

# 初始化用于计算帧率的变量
# 记录上一帧处理的时间
prev_time = time.time()
# 记录已处理的帧数
frame_count = 0
# 存储计算得到的帧率
fps = 0
# 记录最近 10 帧的处理时间
frame_times = [0] * 10
# 记录当前在 frame_times 列表中的索引位置
index = 0
