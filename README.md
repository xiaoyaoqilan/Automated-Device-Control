# Automated-Device-Control

## 项目介绍

这是一个基于 [Open-AutoGLM](https://github.com/zai-org/Open-AutoGLM) 构建的智能设备控制服务，支持通过MCP协议接入[小智AI](https://xiaozhi.me/)，实现对安卓设备的自动化控制。

**核心功能**：
- 安卓设备自动化控制
- 视觉识别与分析
- 语音识别集成
- Docker一键部署
- 支持物理手机和模拟器接入
- 开源到GitHub平台

## 环境准备

### 1. ADB (Android Debug Bridge)

1. 下载官方 ADB [安装包](https://developer.android.com/tools/releases/platform-tools?hl=zh-cn)，并解压到自定义路径
2. 配置环境变量

- MacOS 配置方法：在 `Terminal` 或者任何命令行工具里

  ```bash
  # 假设解压后的目录为 ~/Downlaods/platform-tools。如果不是请自行调整命令。
  export PATH=${PATH}:~/Downloads/platform-tools
  ```

- Windows 配置方法：可参考 [第三方教程](https://blog.csdn.net/x2584179909/article/details/108319973) 进行配置。

### 2. Android 7.0+ 的设备或模拟器，并启用 `开发者模式` 和 `USB 调试`

1. 开发者模式启用：通常启用方法是，找到 `设置-关于手机-版本号` 然后连续快速点击 10
   次左右，直到弹出弹窗显示“开发者模式已启用”。不同手机会有些许差别，如果找不到，可以上网搜索一下教程。
2. USB 调试启用：启用开发者模式之后，会出现 `设置-开发者选项-USB 调试`，勾选启用
3. 部分机型在设置开发者选项以后, 可能需要重启设备才能生效. 可以测试一下: 将手机用USB数据线连接到电脑后, `adb devices`
   查看是否有设备信息, 如果没有说明连接失败.

**请务必仔细检查相关权限**

![权限](resources/screenshot-20251209-181423.png)

### 3. 安装 ADB Keyboard（用于文本输入）

下载 [安装包](https://github.com/senzhk/ADBKeyBoard/blob/master/ADBKeyboard.apk) 并在对应的安卓设备中进行安装。
注意，安装完成后还需要到 `设置-输入法` 或者 `设置-键盘列表` 中启用 `ADB Keyboard` 才能生效

## 部署准备工作

### 1. 安装依赖

```bash
conda remove -n autoglm --all -y
conda create -n autoglm python=3.10 -y
conda activate autoglm

pip install -r requirements.txt 
```

### 2. 配置 ADB

确认 **USB数据线具有数据传输功能**, 而不是仅有充电功能

确保已安装 ADB 并使用 **USB数据线** 连接设备：

```bash
# 检查已连接的设备
adb devices

# 输出结果应显示你的设备，如：
# List of devices attached
# emulator-5554   device
```

### 3. 配置视觉模型和小智MCP接入点
3.1 复制 `config.yaml` 为 `.config.yaml` 文件。

3.2 登录`小智AI`或者`你私有化部署的智控台`，获取智能体的MCP接入点地址。

3.3 编辑 `.config.yaml` 文件，将获取到的MCP接入点地址替换到 `mcp_endpoint` 字段中。

3.4 如果你的 `.config.yaml`选择了 `ChatGLMVLLM` 作为视觉语言大模型，那么请前往[智谱AI](https://open.bigmodel.cn/usercenter/proj-mgmt/apikeys)平台，获取你的密钥。请主要账户余额充足，否则会导致调用失败。

3.5 编辑 `.config.yaml` 文件，将获取到的密钥替换到 `VLLM`下的 `ChatGLMVLLM`下的 `api_key` 字段中。

### 4. 运行服务
#### Linux/macOS:

```bash
./start_mcp_service.sh
```

#### Windows:

```batch
python mcp_pipe.py mobile_agent_server.py
```

## 5. Docker 一键部署

### 5.1 前置条件

- 安装 [Docker](https://docs.docker.com/get-docker/)
- 安装 [Docker Compose](https://docs.docker.com/compose/install/)
- 确保设备已连接并启用 USB 调试

### 5.2 快速启动

```bash
# 克隆仓库
git clone https://github.com/xiaoyaoqilan/Automated-Device-Control.git
cd Automated-Device-Control

# 配置环境变量（可选）
echo "PHONE_AGENT_DEVICE_ID=127.0.0.1:5557" > .env
echo "PHONE_AGENT_API_KEY=你的智谱AI密钥" >> .env

# 启动服务
docker-compose up -d

# 查看日志
docker-compose logs -f
```

### 5.3 配置说明

**环境变量配置**（在 `.env` 文件中设置）：

```env
# 设备 ID（从 adb devices 命令获取）
PHONE_AGENT_DEVICE_ID=127.0.0.1:5557

# 智谱AI API 密钥
PHONE_AGENT_API_KEY=你的智谱AI密钥

# 模型配置（可选）
PHONE_AGENT_BASE_URL=https://open.bigmodel.cn/api/paas/v4/
PHONE_AGENT_MODEL=autoglm-phone
```

### 5.4 常见问题

**问题**：容器无法访问 ADB 设备
**解决**：确保使用 `network_mode: host` 网络模式，并挂载 USB 设备

**问题**：服务启动失败
**解决**：查看日志 `docker-compose logs`，检查配置和依赖

## 6. 手机接入指南

### 6.1 安卓手机接入

**步骤 1：启用开发者模式**
1. 打开手机 "设置" → "关于手机"
2. 连续点击 "版本号" 7 次，直到提示 "开发者模式已启用"

**步骤 2：启用 USB 调试**
1. 返回 "设置" → "系统和更新" → "开发者选项"
2. 开启 "USB 调试"
3. 开启 "USB 安装"（可选）

**步骤 3：连接电脑**
1. 使用 USB 数据线连接手机到电脑
2. 手机会弹出 "允许 USB 调试" 提示，点击 "允许"

**步骤 4：验证连接**
```bash
adb devices
# 输出应显示设备，如：127.0.0.1:5557 device
```

### 6.2 模拟器接入

**雷电模拟器**
1. 启动雷电模拟器
2. 在模拟器中启用开发者模式和 USB 调试
3. 连接到模拟器：
   ```bash
   adb connect 127.0.0.1:5554
   ```

**Android Studio AVD**
1. 启动虚拟设备
2. 直接使用：
   ```bash
   adb devices
   # 输出应显示：emulator-5554 device
   ```

### 6.3 无线连接（可选）

**步骤 1：启用 TCP/IP**
```bash
# 先通过 USB 连接设备
adb tcpip 5555
```

**步骤 2：无线连接**
```bash
# 断开 USB，使用 IP 连接
adb connect 手机IP:5555
```

## 7. 开源信息

### 7.1 GitHub 仓库

**项目地址**：[https://github.com/xiaoyaoqilan/Automated-Device-Control](https://github.com/xiaoyaoqilan/Automated-Device-Control)

### 7.2 开源指南

**如何使用**：
1. 克隆仓库：`git clone https://github.com/xiaoyaoqilan/Automated-Device-Control.git`
2. 按照 README.md 配置环境
3. 启动服务

**贡献指南**：
欢迎提交 Issue 和 Pull Request！

**贡献流程**：
1. Fork 仓库
2. 创建特性分支：`git checkout -b feature/your-feature`
3. 提交更改：`git commit -m "Add your feature"`
4. 推送到分支：`git push origin feature/your-feature`
5. 创建 Pull Request

### 7.3 许可证

本项目采用 MIT 许可证。

## 8. 功能测试

### 8.1 基础测试

```bash
# 测试打开设置
python main.py --device-id 127.0.0.1:5557 "打开设置"

# 测试浏览器搜索
python main.py --device-id 127.0.0.1:5557 "打开浏览器搜索天气"
```

### 8.2 高级测试

```bash
# 测试电商操作
python main.py --device-id 127.0.0.1:5557 "打开淘宝搜索小智虾哥，然后点击第一个商品"

# 测试社交操作
python main.py --device-id 127.0.0.1:5557 "打开微信，发送消息给文件传输助手说'测试消息'"
```

## 9. 技术栈

- **后端**：Python 3.10+
- **设备控制**：ADB (Android Debug Bridge)
- **AI 模型**：智谱AI ChatGLM、阿里云 Qwen 等
- **MCP 框架**：FastMCP
- **容器化**：Docker、Docker Compose
- **部署**：支持本地部署和容器部署

## 10. 常见问题

### 10.1 ADB 连接问题

**问题**：`adb devices` 不显示设备
**解决**：
- 检查 USB 调试是否启用
- 检查 USB 数据线是否支持数据传输
- 重新安装设备驱动

### 10.2 模型调用失败

**问题**：API 调用失败
**解决**：
- 检查 API 密钥是否正确
- 检查账户余额是否充足
- 检查网络连接

### 10.3 操作执行失败

**问题**：操作无法执行
**解决**：
- 检查应用是否已安装
- 检查屏幕是否正常显示
- 检查设备权限

## 11. 联系我们

如有问题或建议，欢迎通过以下方式联系：

- **GitHub Issues**：[https://github.com/xiaoyaoqilan/Automated-Device-Control/issues](https://github.com/xiaoyaoqilan/Automated-Device-Control/issues)
- **GitHub 讨论**：[https://github.com/xiaoyaoqilan/Automated-Device-Control/discussions](https://github.com/xiaoyaoqilan/Automated-Device-Control/discussions)

---

**项目维护**：[xiaoyaoqilan](https://github.com/xiaoyaoqilan)
**最后更新**：2026-02-15