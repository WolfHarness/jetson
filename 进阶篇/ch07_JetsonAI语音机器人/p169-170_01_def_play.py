# 出处: 《NVIDIA Jetson AI硬件开发实战：进阶篇》第7章 JetsonAI语音机器人 · 印刷第169-170页 (PDF第179页, PDF第180页)
# 上下文: 接着，构建音频播放函数，播放音频数据。

def play(self, audio_input, samplerate=None):
    """
    播放音频数据，可以传入音频文件路径或音频数据数组。

    :param audio_input: 音频输入，可以是音频文件的路径（字符串类型）或音频数据数组（numpy 数组类型）。
    :param samplerate: 若audio_input为音频数据数组，需要提供该音频数据的采样率；若为文件路径则不需要提供。
    """
    try:
        if isinstance(audio_input, str):
            # 若传入的是音频文件路径，使用soundfile库读取文件内容和采样率
            data, sr = sf.read(audio_input)
        else:
            if samplerate is None:
                # 若传入的是音频数据数组但未提供采样率，抛出异常，提示必须提供采样率
                raise ValueError("必须提供采样率参数")
            # 将传入的音频数据数组赋值给data
            data = audio_input
            # 将传入的采样率赋值给sr
            sr = samplerate

        # 获取输出设备支持的有效采样率
        self.output_sample_rate = self._get_valid_sample_rate(self.output_device_id, sr, mode='output')

        if sr != self.output_sample_rate:
            # 若原始采样率和输出设备支持的采样率不一致，输出重采样信息
            print(f"重采样 {sr}Hz -> {self.output_sample_rate}Hz")
            # 调用 _resample_audio 方法对音频数据进行重采样
            data = self._resample_audio(data, sr, self.output_sample_rate)

        # 输出开始播放的提示信息
        print("开始播放...")
        # 使用sounddevice库的play函数播放音频数据
        sd.play(data, self.output_sample_rate, device=self.output_device_id)
        # 等待播放完成
        sd.wait()
        # 输出播放完成的提示信息
        print("播放完成")
    except (sd.PortAudioError, sf.SoundFileError) as e:
        # 若播放过程中出现PortAudio或SoundFile相关错误，输出错误信息
        print(f"播放过程中发生错误，错误信息: {str(e)}")
