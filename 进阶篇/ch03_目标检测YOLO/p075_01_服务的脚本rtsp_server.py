# 出处: 《NVIDIA Jetson AI硬件开发实战：进阶篇》第3章 目标检测YOLO · 印刷第075页 (PDF第85页)
# 上下文: 先构建用于RTSP 服务的脚本rtsp_server.py。 ／ RTSP 服务的初始化。

import sys
import gi
import socket
import requests  # 用于获取公网IP地址
gi.require_version('Gst', '1.0')
gi.require_version('GstRtspServer', '1.0')
from gi.repository import GObject, Gst, GstRtspServer, GLib

# 初始化GStreamer
Gst.init(None)
