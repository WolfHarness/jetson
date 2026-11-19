# 出处: 《NVIDIA Jetson AI硬件开发实战：进阶篇》第7章 JetsonAI语音机器人 · 印刷第179-180页 (PDF第189页, PDF第190页)
# 上下文: 上文函数的具体实现如下所示。 ／ 在上述代码实现中，通过以下代码过滤用户意图关键词。

def _handle_light_intent(self, user_input, default_reply):
    red_keywords = ["亮红灯", "开红灯", "打开红灯"]
    green_keywords = ["亮绿灯", "开绿灯", "打开绿灯"]
    blue_keywords = ["亮蓝灯", "开蓝灯", "打开蓝灯"]
    all_on_keywords = ["开灯", "打开灯"]
    off_keywords = ["关灯", "关闭灯"]

    if any(keyword in user_input.lower() for keyword in red_keywords):
        success = self.rgb_controller.red_blink()
        return "已为您成功打开红灯。" if success else "打开红灯时出现问题，请检查GPIO状态。"
    elif any(keyword in user_input.lower() for keyword in green_keywords):
        success = self.rgb_controller.green_blink()
        return "已为您成功打开绿灯。" if success else "打开绿灯时出现问题，请检查GPIO状态。"
    elif any(keyword in user_input.lower() for keyword in blue_keywords):
        success = self.rgb_controller.blue_blink()
        return "已为您成功打开蓝灯。" if success else "打开蓝灯时出现问题，请检查GPIO状态。"
    elif any(keyword in user_input.lower() for keyword in all_on_keywords):
        success = self.rgb_controller.turn_on()
        return "已为您成功打开所有灯光。" if success else "打开所有灯光时出现问题，请检查GPIO状态。"
    elif any(keyword in user_input.lower() for keyword in off_keywords):
        success = self.rgb_controller.turn_off()
        return "已为您成功关闭所有灯光。" if success else "关闭所有灯光时出现问题，请检查GPIO状态。"
    return default_reply
