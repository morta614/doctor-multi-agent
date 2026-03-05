# Doctor Multi-Agent - 多 Agent 一键部署工具

## 📋 简介

Doctor Multi-Agent 是一个支持一键部署多个 AI Agent 的工具，让其他 AI 也能轻松部署到不同电脑。

## 🎯 功能

### 核心功能

1. **多 Agent 管理**：支持管理多个 AI Agent
2. **一键部署**：自动化安装和配置
3. **Web 界面**：简单易用的控制面板
4. **状态监控**：实时监控各 Agent 运行状态

### 支持的 Agent

- OpenClaw 本地 Agent
- 自定义 Python Agent
- 未来支持：Claude Code、Pi Agent 等

## 🚀 快速开始

### 方式一：一键安装包（推荐）

1. 下载 `doctor-multi-agent-一键安装包.zip`
2. 解压缩到任意目录
3. 双击运行 `一键安装.bat`
4. 安装完成后，双击运行 `启动工具.bat`
5. 浏览器自动打开 http://localhost:8502

### 方式二：手动安装

#### 1. 安装 Python

- 访问：https://www.python.org/downloads/
- 下载 Python 3.7 或更高版本
- 安装时**勾选 "Add Python to PATH"**
- 安装完成后**重启电脑**

#### 2. 安装依赖

```bash
pip install streamlit requests psutil
```

或使用清华镜像（国内更快）：

```bash
pip install -r requirements.txt -i https://pypi.tuna.tsinghua.edu.cn/simple
```

#### 3. 启动工具

```bash
streamlit run doctor_app.py
```

## 📖 使用教程

### Agent 管理

1. 添加新 Agent
2. 配置 Agent 参数
3. 启动/停止 Agent
4. 查看 Agent 日志

### 状态监控

1. 实时查看 Agent 运行状态
2. 监控系统资源使用
3. 查看错误日志

## 🛠️ 技术栈

- **Python**：3.7+
- **Web 框架**：Streamlit
- **进程管理**：subprocess + psutil

## 🎯 系统要求

| 项目 | 要求 |
|------|------|
| 操作系统 | Windows 10/11 (64位）|
| Python | 3.7 或更高版本 |
| 内存 | 4GB 或更多（推荐 8GB+）|
| 磁盘空间 | 1GB 或更多 |

## 📋 文件说明

| 文件 | 说明 |
|------|------|
| `doctor_app.py` | 主程序 |
| `requirements.txt` | Python 依赖列表 |
| `一键安装.bat` | 自动安装脚本 |
| `启动工具.bat` | 启动脚本 |

## 🔧 配置说明

### Agent 配置

每个 Agent 需要配置以下参数：

- **名称**：Agent 的唯一标识
- **类型**：OpenClaw/Custom
- **命令**：启动命令
- **工作目录**：Agent 运行目录
- **环境变量**：所需的环境变量

### 全局配置

- **端口**：Web 界面端口（默认 8502）
- **日志级别**：DEBUG/INFO/WARNING/ERROR
- **自动启动**：是否开机自动启动

## 🚩 更新日志

### v1.0.0 (2026-03-05)
- 初始版本发布
- 支持多 Agent 管理
- 提供一键安装包
- Web 界面控制

## 📞 技术支持

如有问题，请检查：
1. Python 版本是否 >= 3.7
2. 端口 8502 是否被占用
3. 防火墙是否阻止访问

## 📜 许可证

本项目仅供个人学习使用。

## ⚠️ 注意事项

1. **仅支持 Windows 系统**
2. 需要管理员权限运行安装脚本
3. 首次使用建议测试单个 Agent
4. 多 Agent 同时运行可能占用较多资源

---

**开发团队**：墨斗 (Modou)
**版本**：v1.0.0
**最后更新**：2026-03-05
