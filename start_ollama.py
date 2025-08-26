#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import os
import subprocess
import socket
import time
import sys
from pathlib import Path

"""
Stock-AI-MVP 启动脚本
此脚本用于启动Ollama服务和FastAPI服务，替代原来的PowerShell脚本
"""

# 设置编码
if hasattr(sys.stdout, 'encoding'):
    sys.stdout.reconfigure(encoding='utf-8')
if hasattr(sys.stderr, 'encoding'):
    sys.stderr.reconfigure(encoding='utf-8')

print("[Info] Starting Stock-AI-MVP with Ollama...")

# 检查Ollama是否已安装
try:
    subprocess.run(["ollama", "--version"], check=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    print("[Info] Ollama is already installed.")
except subprocess.CalledProcessError:
    print("[Error] Ollama not found! Please install Ollama first.")
    print("[Info] Download from: https://ollama.com/")
    sys.exit(1)
except FileNotFoundError:
    print("[Error] Ollama not found! Please install Ollama first.")
    print("[Info] Download from: https://ollama.com/")
    sys.exit(1)

# 设置Ollama模型存储路径为H:\ollama-models
o_env = os.environ.copy()
o_env["OLLAMA_MODELS"] = "H:\\ollama-models"
print(f"[Info] Setting Ollama model storage path to: H:\\ollama-models")

# 确保模型存储目录存在
model_storage_path = "H:\\ollama-models"
if not os.path.exists(model_storage_path):
    try:
        os.makedirs(model_storage_path)
        print(f"[Info] Created model storage directory: {model_storage_path}")
    except Exception as e:
        print(f"[Warning] Failed to create model storage directory: {e}")
        print("[Warning] Continuing with existing permissions...")

# 定义模型名称
model_name = "modelscope2ollama-registry.azurewebsites.net/qwen/Qwen2.5-7B-Instruct-gguf:Q4_K_M"

print(f"[Info] Checking if model '{model_name}' is available...")

# 检查模型是否已在Ollama中
try:
    model_list = subprocess.run(["ollama", "list"], capture_output=True, text=True, check=True, env=o_env).stdout
    if model_name in model_list:
        print(f"[Info] Model '{model_name}' is already available in Ollama.")
    else:
        # 尝试从网络下载模型
        print("[Info] Model not found, trying to download from network...")
        try:
            subprocess.run(["ollama", "pull", model_name], check=True, env=o_env)
        except subprocess.CalledProcessError as e:
            print(f"[Error] Failed to download model: {e}")
            sys.exit(1)
except subprocess.CalledProcessError as e:
    print(f"[Error] Failed to list models: {e}")
    sys.exit(1)

# 启动Ollama服务
print("[Info] Starting Ollama service...")

try:
    # Windows平台使用shell=True启动后台进程，并设置环境变量
    if os.name == 'nt':
        ollama_process = subprocess.Popen(["ollama", "serve"], shell=True, env=o_env, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    else:
        ollama_process = subprocess.Popen(["ollama", "serve"], env=o_env, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    print("[Info] Waiting for Ollama service to start...")
    time.sleep(5)
except Exception as e:
    print(f"[Error] Failed to start Ollama service: {e}")
    sys.exit(1)

# 启动FastAPI服务
print("[Info] Starting FastAPI server...")
try:
    # 构建uvicorn命令 - 绑定到0.0.0.0并显示详细日志
    if os.name == 'nt':
        fastapi_command = ["powershell.exe", "-Command", "uvicorn main:app --reload --port 8001 --host 0.0.0.0 --log-level debug"]
        # 不使用PIPE，让输出直接显示在终端中
        fastapi_process = subprocess.Popen(fastapi_command, shell=True)
    else:
        fastapi_command = ["uvicorn", "main:app", "--reload", "--port", "8001", "--host", "0.0.0.0", "--log-level", "debug"]
        # 不使用PIPE，让输出直接显示在终端中
        fastapi_process = subprocess.Popen(fastapi_command)
    print("[Info] Waiting for FastAPI server to start...")
    time.sleep(5)
except Exception as e:
    print(f"[Error] Failed to start FastAPI server: {e}")
    # 尝试关闭Ollama服务
    if 'ollama_process' in locals():
        if os.name == 'nt':
            subprocess.run(["taskkill", "/F", "/IM", "ollama.exe"], shell=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
        else:
            ollama_process.terminate()
            try:
                ollama_process.wait(timeout=5)
            except subprocess.TimeoutExpired:
                ollama_process.kill()
    sys.exit(1)

# 检查FastAPI服务是否启动
try:
    sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    sock.connect(("localhost", 8001))
    sock.close()
    print("[Info] FastAPI server has successfully started on port 8001, bound to 0.0.0.0")
except Exception:
    print("[Error] FastAPI server failed to start or port 8001 is not occupied.")
    print("[Error] Please check the error message in the terminal output.")
    # 尝试关闭所有服务
    if 'fastapi_process' in locals():
        if os.name == 'nt':
            subprocess.run(["taskkill", "/F", "/IM", "python.exe", "/IM", "powershell.exe"], shell=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
        else:
            fastapi_process.terminate()
    if 'ollama_process' in locals():
        if os.name == 'nt':
            subprocess.run(["taskkill", "/F", "/IM", "ollama.exe"], shell=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
        else:
            ollama_process.terminate()
    sys.exit(1)

# 显示启动成功信息
print("")
print("Stock-AI-MVP Started Successfully!")
print("")
print("[Success] Stock-AI-MVP with Ollama has been successfully started!")
print("[Info] Ollama server is running at http://localhost:11434")
print("[Info] FastAPI server is running at http://0.0.0.0:8001")
print("[Info] Open index.html to start using.")
print("[Info] For issues, refer to FAQ in README.md.")
print("[Info] Press any key to close all services and exit...")

# 等待用户按键
if os.name == 'nt':  # Windows
    import msvcrt
    msvcrt.getch()
else:  # Unix-like systems
    import termios
    # 保存终端设置
    old_settings = termios.tcgetattr(sys.stdin)
    try:
        # 设置终端为原始模式，不等待换行符
        new_settings = termios.tcgetattr(sys.stdin)
        new_settings[3] = new_settings[3] & ~(termios.ICANON | termios.ECHO)
        termios.tcsetattr(sys.stdin, termios.TCSADRAIN, new_settings)
        sys.stdin.read(1)
    finally:
        # 恢复终端设置
        termios.tcsetattr(sys.stdin, termios.TCSADRAIN, old_settings)

# 关闭所有服务
print("[Info] Closing all services...")

# 关闭FastAPI服务
try:
    if os.name == 'nt':
        subprocess.run(["taskkill", "/F", "/IM", "python.exe", "/IM", "powershell.exe"], shell=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    else:
        if 'fastapi_process' in locals():
            fastapi_process.terminate()
            try:
                fastapi_process.wait(timeout=5)
            except subprocess.TimeoutExpired:
                fastapi_process.kill()
except Exception as e:
    print(f"[Warning] Failed to close FastAPI server properly: {e}")

# 关闭Ollama服务
try:
    if os.name == 'nt':
        subprocess.run(["taskkill", "/F", "/IM", "ollama.exe"], shell=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    else:
        if 'ollama_process' in locals():
            ollama_process.terminate()
            try:
                ollama_process.wait(timeout=5)
            except subprocess.TimeoutExpired:
                ollama_process.kill()
except Exception as e:
    print(f"[Warning] Failed to close Ollama server properly: {e}")

print("[Info] All services have been closed.")