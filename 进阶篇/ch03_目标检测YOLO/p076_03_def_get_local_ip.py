# 出处: 《NVIDIA Jetson AI硬件开发实战：进阶篇》第3章 目标检测YOLO · 印刷第076页 (PDF第86页)
# 上下文: 在RTSP 服务启动的同时，可将IP 地址一同输出出来，以方便后续使用。 ／ 4. 获取内网和公网 IP 地址

def get_local_ip():
    """获取本机的内网IP地址"""
    with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as s:
        try:
            s.connect(("8.8.8.8", 80))  # 连接到Google的公共DNS
            return s.getsockname()[0]
        except Exception:
            return "无法获取内网IP"

def get_public_ip():
    """获取本机的公网IP地址"""
    try:
        response = requests.get('https://api.ipify.org')  # 获取公网IP
        return response.text
    except requests.RequestException:
        return "无法获取公网IP"
