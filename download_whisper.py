#!/usr/bin/env python
"""使用国内镜像下载 whisper 模型"""

import os
import sys

# 设置镜像源
os.environ['HF_ENDPOINT'] = 'https://hf-mirror.com'

print("="*60)
print("正在下载 whisper-base 模型（使用镜像源）")
print("="*60)
print(f"使用镜像: {os.environ['HF_ENDPOINT']}")
print("这可能需要几分钟，请耐心等待...")
print()

try:
    from transformers import WhisperFeatureExtractor, WhisperModel
    
    print("步骤 1/2: 下载 WhisperFeatureExtractor...")
    fe = WhisperFeatureExtractor.from_pretrained("openai/whisper-base")
    print("✓ 完成")
    
    print("\n步骤 2/2: 下载 WhisperModel...")
    model = WhisperModel.from_pretrained("openai/whisper-base")
    print("✓ 完成")
    
    print("\n" + "="*60)
    print("✓ whisper-base 模型下载成功！")
    print("="*60)
    print("\n现在可以启动 SoulX-Singer 项目了！")
    
except Exception as e:
    print(f"\n✗ 下载失败: {e}")
    print("\n尝试其他方法:")
    print("  1. 手动从 https://hf-mirror.com/openai/whisper-base 下载")
    print("  2. 或者配置代理")
    sys.exit(1)
