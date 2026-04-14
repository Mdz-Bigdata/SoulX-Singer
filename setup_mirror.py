#!/usr/bin/env python
"""配置 Hugging Face 国内镜像源"""

import os
import sys

def setup_hf_mirror():
    """设置 Hugging Face 镜像源"""
    mirrors = [
        "https://hf-mirror.com",
        "https://modelscope.cn",
    ]
    
    print("="*60)
    print("配置 Hugging Face 国内镜像源")
    print("="*60)
    
    # 设置环境变量
    os.environ['HF_ENDPOINT'] = mirrors[0]
    os.environ['HF_HOME'] = os.path.expanduser('~/.cache/huggingface')
    
    print(f"✓ 设置 HF_ENDPOINT = {mirrors[0]}")
    print(f"✓ 设置 HF_HOME = {os.environ['HF_HOME']}")
    
    # 也可以设置 transformers 的镜像
    os.environ['TRANSFORMERS_OFFLINE'] = '0'
    
    print("\n镜像源配置完成！")
    print("注意：如果第一个镜像不行，可以尝试其他镜像源")
    print("\n可用镜像源：")
    for i, mirror in enumerate(mirrors, 1):
        print(f"  {i}. {mirror}")
    
    return True

def test_whisper_download():
    """测试下载 whisper 模型"""
    print("\n" + "="*60)
    print("测试 whisper 模型下载")
    print("="*60)
    
    try:
        from transformers import WhisperFeatureExtractor, WhisperModel
        
        print("正在下载 whisper-base 模型（使用镜像源）...")
        print("这可能需要几分钟时间，请耐心等待...")
        
        fe = WhisperFeatureExtractor.from_pretrained("openai/whisper-base")
        print("✓ WhisperFeatureExtractor 下载成功")
        
        model = WhisperModel.from_pretrained("openai/whisper-base")
        print("✓ WhisperModel 下载成功")
        
        print("\n✓ whisper-base 模型下载成功！")
        return True
        
    except Exception as e:
        print(f"\n✗ 下载失败: {e}")
        print("\n建议：")
        print("  1. 检查网络连接")
        print("  2. 尝试使用其他镜像源")
        print("  3. 或者手动从 https://hf-mirror.com/openai/whisper-base 下载")
        return False

def main():
    if not setup_hf_mirror():
        return 1
    
    choice = input("\n是否现在测试下载 whisper 模型？(y/n): ").strip().lower()
    if choice == 'y':
        if test_whisper_download():
            print("\n" + "="*60)
            print("配置完成！现在可以启动项目了")
            print("="*60)
            return 0
        else:
            return 1
    else:
        print("\n配置完成！")
        return 0

if __name__ == "__main__":
    sys.exit(main())
