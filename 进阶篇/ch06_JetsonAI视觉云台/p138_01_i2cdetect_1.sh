# 出处: 《NVIDIA Jetson AI硬件开发实战：进阶篇》第6章 JetsonAI视觉云台 · 印刷第138页 (PDF第148页)
# 上下文: 如下命令检测I2C 设备。 ／ 当PCA9685 与Jetson 连接正常时，可以通过运行i2cdetect 命令来扫描I2C 设备，参考

# 检测Jetson Nano I2C设备，总线编号1
i2cdetect -y -r 1
# 检测Jetson Orin系列 I2C设备，总线编号7
i2cdetect -y -r 7
