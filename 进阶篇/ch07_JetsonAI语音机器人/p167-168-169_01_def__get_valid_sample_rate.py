# 出处: 《NVIDIA Jetson AI硬件开发实战：进阶篇》第7章 JetsonAI语音机器人 · 印刷第167-168-169页 (PDF第177页, PDF第178页, PDF第179页)
# 上下文: 然后构建两个私有函数，用于音频设备采样率适配。

def _get_valid_sample_rate(self, device_id, desired_rate=None, mode='input'):
    """
    获取指定音频设备支持的有效采样率。

    :param device_id: 音频设备的ID。
    :param desired_rate: 用户期望的采样率，若为None则会尝试常见采样率。
    :param mode: 设备模式，'input'表示输入设备，'output'表示输出设备，默认为'input'。
    :return: 设备支持的有效采样率。
    :raises ValueError: 如果无法找到设备支持的采样率。
    """
    # 根据mode参数确定设备类型，用于查询设备信息
    device_type = 'input' if mode == 'input' else 'output'
    # 根据mode参数选择合适的流类，用于测试设备是否支持特定采样率
    stream_class = sd.InputStream if mode == 'input' else sd.OutputStream

    try:
        # 如果用户指定了期望的采样率
        if desired_rate is not None:
            try:
                # 尝试以指定的采样率打开设备流
                with stream_class(device=device_id, samplerate=desired_rate, channels=1):
                    # 若成功打开，返回指定的采样率
                    return desired_rate
            except sd.PortAudioError as e:
                # 若指定的采样率不被支持，输出错误信息
                print(f"用户指定采样率{desired_rate}Hz不被设备支持，错误信息: {str(e)}")

        # 定义常见的采样率列表，用于尝试
        common_rates = [48000, 44100, 16000, 22050, 8000, 96000]
        # 遍历常见采样率列表
        for rate in common_rates:
            try:
                # 尝试以当前采样率打开设备流
                with stream_class(device=device_id, samplerate=rate, channels=1):
                    # 若成功打开，输出切换信息并返回该采样率
                    print(f"自动切换至支持采样率: {rate} Hz")
                    return rate
            except sd.PortAudioError as e:
                # 若当前采样率不被支持，输出错误信息
                print(f"采样率{rate}Hz不被设备支持，错误信息: {str(e)}")

        # 查询设备的默认采样率信息
        device_info = sd.query_devices(device_id, device_type)
        # 获取设备的默认采样率
        default_rate = int(device_info['default_samplerate'])
        try:
            # 尝试以设备的默认采样率打开设备流
            with stream_class(device=device_id, samplerate=default_rate, channels=1):
                # 若成功打开，输出使用设备的默认采样率信息并返回该采样率
                print(f"使用设备的默认采样率: {default_rate} Hz")
                return default_rate
        except (sd.PortAudioError, KeyError) as e:
            # 若出现错误，抛出异常表示无法找到支持的采样率
            raise ValueError(f"无法找到支持的采样率，错误信息: {str(e)}")
    except (sd.PortAudioError, KeyError) as e:
        # 若出现错误，抛出异常表示无法找到支持的采样率
        raise ValueError(f"无法找到支持的采样率，错误信息: {str(e)}")

def _resample_audio(self, data, orig_sr, target_sr):
    """
    使用 scipy.signal.resample 函数对音频数据进行重采样。

    :param data: 原始音频数据，为一维 numpy 数组。
    :param orig_sr: 原始音频数据的采样率。
    :param target_sr: 目标采样率。
    :return: 重采样后的音频数据，为一维 numpy 数组。
    """
    # 根据原始采样率和目标采样率计算重采样后音频数据的长度
    target_length = int(len(data) * target_sr / orig_sr)
    # 使用 scipy.signal.resample 函数进行重采样，该函数能提供比线性插值更专业的重采样效果
    return signal.resample(data, target_length)
def record(self, duration=5, filename="output.wav"):
    """
    录制音频并将其保存为WAV文件。

    :param duration: 录制音频的时长，单位为秒，默认为5s。
    :param filename: 保存录制音频的文件名称，默认为"output.wav"。
    :return: 录制的音频数据和实际使用的采样率，若录制过程中出现错误则返回(None, None)。
    """
    try:
        # 获取输入设备支持的有效采样率
        self.input_sample_rate = self._get_valid_sample_rate(self.input_device_id, self.input_sample_rate, mode='input')
        # 输出开始录音的提示信息
        print("开始录音...")
        # 使用sounddevice库的rec函数开始录制音频
        audio_data = sd.rec(int(duration * self.input_sample_rate),
                            samplerate=self.input_sample_rate,
                            channels=1,
                            device=self.input_device_id,
                            dtype='float32')
        # 等待录制完成
        sd.wait()
        # 使用soundfile库将录制的音频数据保存为WAV文件
        sf.write(filename, audio_data, self.input_sample_rate)
        # 输出录音完成的提示信息
        print("录音完成")
        # 返回录制的音频数据和实际使用的采样率
        return audio_data, self.input_sample_rate
    except (sd.PortAudioError) as e:
        # 若录制过程中出现PortAudio相关错误，输出错误信息
        print(f"录音过程中发生错误，错误信息: {str(e)}")
        # 返回(None, None)表示录制失败
        return None, None
