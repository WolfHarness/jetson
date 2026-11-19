# 出处: 《NVIDIA Jetson AI硬件开发实战：进阶篇》第6章 JetsonAI视觉云台 · 印刷第143页 (PDF第153页)
# 上下文: 根据上述公式，位置式PID 算法实现如下： ／ pid

# 位置式PID算法
class PositionalPID:
    def __init__(self, Kp, Ki, Kd, T):
        self.Kp = Kp         # 比例系数Kp
        self.Ki = Ki         # 积分系数Ki
        self.Kd = Kd         # 微分系数Kd
        self.T = T           # 采样周期T
        self.integral = 0    # 初始积分
        self.prev_error = 0  # 初始上次误差

    # 根据设定值和当前实际值计算控制信号
    def update(self, setpoint, current_value):
        # 计算误差
        error = setpoint - current_value
        # 计算积分
        self.integral += error * self.T
        # 计算微分
        derivative = (error - self.prev_error) / self.T
        # 根据位置式 PID 算法的公式计算控制信号
        output = self.Kp * error + self.Ki * self.integral + self.Kd * derivative
        # 更新误差
        self.prev_error = error
        return output
