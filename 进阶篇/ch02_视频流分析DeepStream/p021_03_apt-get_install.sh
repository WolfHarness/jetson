# 出处: 《NVIDIA Jetson AI硬件开发实战：进阶篇》第2章 视频流分析DeepStream · 印刷第021页 (PDF第31页)
# 上下文: 下命令，先安装所需证书。 ／ 以绑定MetaData 结构与函数，并提供对应的Python 接口。现在来安装gst-python，参考以

# 安装apt-transport-https和ca-certificates包，用于支持HTTPS传输和证书管理
sudo apt-get install -y apt-transport-https ca-certificates -y

# 更新系统的证书颁发机构（CA）证书，确保系统拥有最新的可信根证书
sudo update-ca-certificates
