# 出处: 《NVIDIA Jetson AI硬件开发实战：进阶篇》第7章 JetsonAI语音机器人 · 印刷第167页 (PDF第177页)

class AdaptiveAudioTool:
    def __init__(self, input_device_id=None, output_device_id=None,
            input_sample_rate=44100, output_sample_rate=44100):
        """
        初始化AdaptiveAudioTool类的实例。

        :param input_device_id: 音频输入设备的ID，如果为None则使用默认设备。
        :param output_device_id: 音频输出设备的ID，如果为None则使用默认设备。
        :param input_sample_rate: 音频输入设备的期望采样率，默认为44100 Hz。
        :param output_sample_rate: 音频输出设备的期望采样率，默认为44100 Hz。
        """
        # 存储音频输入设备的ID
        self.input_device_id = input_device_id
        # 存储音频输出设备的ID
        self.output_device_id = output_device_id
        # 存储音频输入设备的期望采样率
        self.input_sample_rate = input_sample_rate
        # 存储音频输出设备的期望采样率
        self.output_sample_rate = output_sample_rate
