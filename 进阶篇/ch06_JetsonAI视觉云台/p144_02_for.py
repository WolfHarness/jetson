# 出处: 《NVIDIA Jetson AI硬件开发实战：进阶篇》第6章 JetsonAI视觉云台 · 印刷第144页 (PDF第154页)
# 上下文: 接下来，进行100 次循环，来模拟舵机根据PID 信号移动。 ／ 控制目标值与实际值。

# 进行100次控制循环
for _ in range(100):
    # 调用PID对象的update方法，根据设定值和当前实际值计算控制信号
    control_signal = pid.update(setpoint, current_value)
    # 这里简单假设控制信号直接影响当前值，将控制信号乘以0.1累加到当前实际值上
    current_value += control_signal * 0.1
    # 输出当前实际值和控制信号的值
    print(f"Current Value: {current_value}, Control Signal: {control_signal}")
