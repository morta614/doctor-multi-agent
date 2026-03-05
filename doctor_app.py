#!/usr/bin/env python3
"""
Doctor Multi-Agent - 多 Agent 管理工具
功能：
1. 管理多个 AI Agent
2. 启动/停止 Agent
3. 监控运行状态
4. 查看日志

使用方法：
streamlit run doctor_app.py
"""

import streamlit as st
import subprocess
import psutil
import pandas as pd
import json
import os
from pathlib import Path
from datetime import datetime
from dataclasses import dataclass, asdict
from typing import Dict, List, Optional

st.set_page_config(
    page_title="Doctor Multi-Agent",
    layout="wide",
    initial_sidebar_state="expanded"
)

# 侧边栏
st.sidebar.title("🤖 Doctor Multi-Agent")
st.sidebar.markdown("""
### 功能介绍
- **Agent 管理**：添加、配置、删除 Agent
- **启动控制**：一键启动/停止 Agent
- **状态监控**：实时查看 Agent 状态
- **日志查看**：查看 Agent 运行日志
""")

# 数据存储
DATA_FILE = Path(__file__).parent / "agents.json"
LOG_DIR = Path(__file__).parent / "logs"
LOG_DIR.mkdir(exist_ok=True)

@dataclass
class Agent:
    name: str
    agent_type: str
    command: str
    working_dir: str
    env_vars: Dict[str, str]
    auto_start: bool
    status: str = "stopped"
    pid: int = 0

def load_agents() -> List[Agent]:
    """加载 Agent 配置"""
    if not DATA_FILE.exists():
        return []
    with open(DATA_FILE, 'r', encoding='utf-8') as f:
        data = json.load(f)
    return [Agent(**item) for item in data]

def save_agents(agents: List[Agent]):
    """保存 Agent 配置"""
    data = [asdict(agent) for agent in agents]
    with open(DATA_FILE, 'w', encoding='utf-8') as f:
        json.dump(data, f, ensure_ascii=False, indent=2)

def get_agent_status(pid: int) -> str:
    """获取 Agent 运行状态"""
    if pid == 0:
        return "stopped"
    try:
        process = psutil.Process(pid)
        return process.status()
    except psutil.NoSuchProcess:
        return "stopped"

def start_agent(agent: Agent) -> bool:
    """启动 Agent"""
    try:
        env = os.environ.copy()
        env.update(agent.env_vars)

        process = subprocess.Popen(
            agent.command,
            shell=True,
            cwd=agent.working_dir,
            env=env,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            text=True
        )

        agent.status = "running"
        agent.pid = process.pid

        # 保存日志
        log_file = LOG_DIR / f"{agent.name}_{datetime.now().strftime('%Y%m%d_%H%M%S')}.log"
        with open(log_file, 'w', encoding='utf-8') as f:
            f.write(f"=== Agent 启动 ===\n")
            f.write(f"时间：{datetime.now()}\n")
            f.write(f"命令：{agent.command}\n")
            f.write(f"工作目录：{agent.working_dir}\n\n")

        return True
    except Exception as e:
        st.error(f"启动失败：{e}")
        return False

def stop_agent(agent: Agent) -> bool:
    """停止 Agent"""
    try:
        if agent.pid == 0:
            return False

        process = psutil.Process(agent.pid)
        process.terminate()

        # 等待进程结束（最多 5 秒）
        try:
            process.wait(timeout=5)
        except psutil.TimeoutExpired:
            process.kill()

        agent.status = "stopped"
        agent.pid = 0
        return True
    except Exception as e:
        st.error(f"停止失败：{e}")
        return False

# 创建标签页
tab1, tab2, tab3, tab4 = st.tabs(["🤖 Agent 管理", "🚀 启动控制", "📊 状态监控", "📋 日志查看"])

# ============ Tab 1: Agent 管理 ============
with tab1:
    st.markdown("### 🤖 Agent 管理")

    agents = load_agents()

    # 添加新 Agent
    with st.expander("➕ 添加新 Agent", expanded=False):
        with st.form("add_agent"):
            col1, col2 = st.columns(2)
            with col1:
                name = st.text_input("Agent 名称", placeholder="例如：openclaw-agent")
                agent_type = st.selectbox(
                    "Agent 类型",
                    options=["OpenClaw", "Custom"],
                    help="OpenClaw：标准的 OpenClaw Agent；Custom：自定义 Python Agent"
                )
            with col2:
                command = st.text_input("启动命令", placeholder="例如：openclaw gateway")
                working_dir = st.text_input("工作目录", placeholder="例如：C:\\Users\\morta\\.openclaw\\instances\\myagent")

            st.markdown("#### 环境变量（可选）")
            env_input = st.text_area(
                "环境变量（JSON 格式）",
                placeholder='{\n  "OPENCLAW_CONFIG": "path/to/config.json"\n}',
                height=100
            )

            auto_start = st.checkbox("开机自动启动")

            col1, col2 = st.columns(2)
            with col1:
                submitted = st.form_submit_button("添加 Agent", type="primary")
            with col2:
                test_button = st.form_submit_button("测试命令")

        if submitted:
            try:
                env_vars = json.loads(env_input) if env_input else {}
                new_agent = Agent(
                    name=name,
                    agent_type=agent_type,
                    command=command,
                    working_dir=working_dir,
                    env_vars=env_vars,
                    auto_start=auto_start
                )
                agents.append(new_agent)
                save_agents(agents)
                st.success(f"✅ Agent '{name}' 已添加")
                st.rerun()
            except Exception as e:
                st.error(f"添加失败：{e}")

        if test_button:
            try:
                result = subprocess.run(command, shell=True, cwd=working_dir, capture_output=True, text=True, timeout=5)
                st.markdown("#### 测试结果")
                st.code(result.stdout or result.stderr, language="text")
            except Exception as e:
                st.error(f"测试失败：{e}")

    # 显示 Agent 列表
    if agents:
        st.markdown("### 已配置的 Agent")

        for idx, agent in enumerate(agents):
            with st.expander(f"📦 {agent.name} - {agent.status}", expanded=False):
                col1, col2, col3 = st.columns(3)

                with col1:
                    st.markdown(f"**类型**：{agent.agent_type}")
                    st.markdown(f"**状态**：{agent.status}")
                    st.markdown(f"**自动启动**：{'是' if agent.auto_start else '否'}")

                with col2:
                    st.markdown(f"**命令**：{agent.command}")
                    st.markdown(f"**目录**：{agent.working_dir}")
                    if agent.env_vars:
                        st.markdown(f"**环境变量**：{len(agent.env_vars)} 个")

                with col3:
                    col3a, col3b = st.columns(2)
                    with col3a:
                        if st.button(f"🗑️ 删除", key=f"delete_{idx}"):
                            agents.pop(idx)
                            save_agents(agents)
                            st.success(f"✅ Agent '{agent.name}' 已删除")
                            st.rerun()
                    with col3b:
                        if st.button(f"✏️ 编辑", key=f"edit_{idx}"):
                            st.info("编辑功能开发中...")

    else:
        st.info("暂无配置的 Agent，请添加新 Agent")

# ============ Tab 2: 启动控制 ============
with tab2:
    st.markdown("### 🚀 启动控制")

    agents = load_agents()

    if not agents:
        st.warning("暂无配置的 Agent")
    else:
        col1, col2 = st.columns(2)

        with col1:
            st.markdown("#### 启动 Agent")
            for idx, agent in enumerate(agents):
                col1a, col1b = st.columns([3, 1])
                with col1a:
                    if st.button(f"▶️ 启动", key=f"start_{idx}"):
                        if start_agent(agent):
                            save_agents(agents)
                            st.success(f"✅ Agent '{agent.name}' 已启动")
                            st.rerun()
                with col1b:
                    if st.button(f"⏹️ 停止", key=f"stop_{idx}"):
                        if stop_agent(agent):
                            save_agents(agents)
                            st.success(f"✅ Agent '{agent.name}' 已停止")
                            st.rerun()

        with col2:
            st.markdown("#### 批量操作")
            col2a, col2b = st.columns(2)
            with col2a:
                if st.button("▶️ 启动所有", type="primary"):
                    success_count = 0
                    for agent in agents:
                        if start_agent(agent):
                            success_count += 1
                    save_agents(agents)
                    st.success(f"✅ 已启动 {success_count}/{len(agents)} 个 Agent")
                    st.rerun()
            with col2b:
                if st.button("⏹️ 停止所有"):
                    success_count = 0
                    for agent in agents:
                        if stop_agent(agent):
                            success_count += 1
                    save_agents(agents)
                    st.success(f"✅ 已停止 {success_count}/{len(agents)} 个 Agent")
                    st.rerun()

# ============ Tab 3: 状态监控 ============
with tab3:
    st.markdown("### 📊 状态监控")

    agents = load_agents()

    if not agents:
        st.warning("暂无配置的 Agent")
    else:
        # 显示系统资源
        cpu_percent = psutil.cpu_percent(interval=1)
        memory = psutil.virtual_memory()

        col1, col2, col3 = st.columns(3)
        with col1:
            st.metric("CPU 使用率", f"{cpu_percent}%")
        with col2:
            st.metric("内存使用", f"{memory.percent}%")
        with col3:
            st.metric("Agent 数量", f"{len(agents)}")

        st.markdown("---")
        st.markdown("### Agent 状态")

        # 显示每个 Agent 的状态
        status_data = []
        for idx, agent in enumerate(agents):
            agent.status = get_agent_status(agent.pid)

            # 获取 Agent 进程的资源使用
            cpu = 0
            mem = 0
            if agent.status == "running" and agent.pid != 0:
                try:
                    process = psutil.Process(agent.pid)
                    cpu = process.cpu_percent()
                    mem = process.memory_info().rss / 1024 / 1024  # MB
                except psutil.NoSuchProcess:
                    agent.status = "stopped"
                    agent.pid = 0
                    save_agents(agents)

            status_data.append({
                "Agent": agent.name,
                "状态": agent.status,
                "PID": agent.pid,
                "CPU (%)": f"{cpu:.1f}" if cpu > 0 else "-",
                "内存 (MB)": f"{mem:.1f}" if mem > 0 else "-",
                "类型": agent.agent_type
            })

        if status_data:
            df = pd.DataFrame(status_data)
            st.dataframe(df, use_container_width=True, hide_index=True)
            save_agents(agents)

# ============ Tab 4: 日志查看 ============
with tab4:
    st.markdown("### 📋 日志查看")

    log_files = list(LOG_DIR.glob("*.log"))

    if not log_files:
        st.info("暂无日志文件")
    else:
        # 日志文件选择
        log_file = st.selectbox(
            "选择日志文件",
            options=[f.name for f in sorted(log_files, reverse=True)],
            format_func=lambda x: f"{x} ({datetime.strptime(x.split('_')[1].split('.')[0], '%Y%m%d_%H%M%S').strftime('%Y-%m-%d %H:%M:%S')})"
        )

        # 显示日志内容
        selected_log = LOG_DIR / log_file

        if selected_log.exists():
            col1, col2 = st.columns([3, 1])

            with col1:
                st.markdown(f"**日志文件**：{log_file}")

                # 读取并显示日志
                with open(selected_log, 'r', encoding='utf-8', errors='ignore') as f:
                    log_content = f.read()

                st.text_area("日志内容", log_content, height=400)

            with col2:
                if st.button("🗑️ 清空日志"):
                    try:
                        for f in log_files:
                            f.unlink()
                        st.success("✅ 日志已清空")
                        st.rerun()
                    except Exception as e:
                        st.error(f"清空失败：{e}")

                if st.button("📥 下载日志"):
                    with open(selected_log, 'r', encoding='utf-8') as f:
                        st.download_button(
                            label="下载",
                            data=f.read(),
                            file_name=log_file,
                            mime="text/plain"
                        )
        else:
            st.error(f"日志文件不存在：{selected_log}")

# 侧边栏操作
st.sidebar.markdown("---")
st.sidebar.markdown("### 🔧 配置")
st.sidebar.text_input("Web 端口", value="8502", help="修改后需要重启工具")
st.sidebar.selectbox("日志级别", ["INFO", "DEBUG", "WARNING", "ERROR"])

st.sidebar.markdown("---")
st.sidebar.markdown("### 📚 相关链接")
st.sidebar.link_button("📖 使用说明", "https://github.com/morta614/doctor-multi-agent")
st.sidebar.link_button("🐛 问题反馈", "https://github.com/morta614/doctor-multi-agent/issues")

st.sidebar.markdown("---")
st.sidebar.markdown(f"### ℹ️ 版本信息")
st.sidebar.markdown("**版本**：v1.0.0")
st.sidebar.markdown("**更新**：2026-03-05")
st.sidebar.markdown("**开发者**：墨斗 (Modou)")
