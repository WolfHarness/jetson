# 出处: 《NVIDIA Jetson AI硬件开发实战：进阶篇》第6章 JetsonAI视觉云台 · 印刷第145-146页 (PDF第155页, PDF第156页)
# 上下文: 参考位置式PID 算法，增量式PID 算法使用示例如下所示。 ／ 所以对于内存要求较低。

# 使用示例
pid = IncrementalPID(Kp=1.0, Ki=0.1, Kd=0.01, T=0.1)
setpoint = 50
current_value = 0
for _ in range(100):
    control_signal = pid.update(setpoint, current_value)
    # 这里简单假设控制信号直接影响当前值
    current_value += control_signal * 0.1
    print(f"Current Value: {current_value}, Control Signal: {control_signal}")
