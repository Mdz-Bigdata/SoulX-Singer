#!/usr/bin/env python
import os
import sys
import subprocess
from pathlib import Path

def run_command(cmd, description=""):
    """运行命令并返回是否成功"""
    print(f"\n{'='*60}")
    if description:
        print(description)
    print(f"执行: {cmd}")
    print('='*60)
    try:
        result = subprocess.run(cmd, shell=True, check=True)
        return True
    except subprocess.CalledProcessError as e:
        print(f"错误: {e}")
        return False

def check_python_version():
    """检查 Python 版本"""
    print(f"Python 版本: {sys.version}")
    major, minor = sys.version_info.major, sys.version_info.minor
    if (major, minor) not in [(3, 10), (3, 11), (3, 12)]:
        print(f"⚠️  警告: 推荐使用 Python 3.10-3.12，当前使用 {major}.{minor}")
    return True

def check_nltk_data():
    """检查并下载 NLTK 数据"""
    print("\n检查 NLTK 数据...")
    try:
        import nltk
        packages = [
            ('averaged_perceptron_tagger', 'taggers/averaged_perceptron_tagger'),
            ('cmudict', 'corpora/cmudict'),
            ('punkt', 'tokenizers/punkt')
        ]
        
        for pkg_name, pkg_path in packages:
            try:
                nltk.data.find(pkg_path)
                print(f"  ✓ {pkg_name} 已存在")
            except:
                print(f"  正在下载 {pkg_name}...")
                nltk.download(pkg_name, quiet=True)
                print(f"  ✓ {pkg_name} 下载完成")
        
        print("✓ NLTK 数据检查完成")
        return True
    except Exception as e:
        print(f"✗ NLTK 检查失败: {e}")
        return False

def check_models():
    """检查预训练模型"""
    print("\n检查预训练模型...")
    model_dir = Path("pretrained_models/SoulX-Singer")
    preprocess_dir = Path("pretrained_models/SoulX-Singer-Preprocess")
    
    model_exists = model_dir.exists() and any(model_dir.iterdir())
    preprocess_exists = preprocess_dir.exists() and any(preprocess_dir.iterdir())
    
    if model_exists and preprocess_exists:
        print("✓ 预训练模型已存在")
        return True
    else:
        print("⚠️  预训练模型不存在或不完整")
        print("   请运行: python download_models.py")
        print("   或从 Hugging Face 手动下载")
        return False

def main():
    print("="*60)
    print("  SoulX-Singer 项目启动器")
    print("="*60)
    
    # 1. 检查 Python 版本
    if not check_python_version():
        return 1
    
    # 2. 检查 NLTK 数据
    if not check_nltk_data():
        return 1
    
    # 3. 检查预训练模型
    models_ok = check_models()
    
    print("\n" + "="*60)
    print("启动选项:")
    print("  1. 歌声合成 WebUI (SVS)")
    print("  2. 歌声转换 WebUI (SVC)")
    print("  3. 下载预训练模型")
    print("  4. 退出")
    print("="*60)
    
    choice = input("\n请选择 [1-4]: ").strip()
    
    if choice == "1":
        print("\n启动歌声合成 WebUI...")
        os.system("python webui.py")
    elif choice == "2":
        print("\n启动歌声转换 WebUI...")
        os.system("python webui_svc.py")
    elif choice == "3":
        print("\n下载预训练模型...")
        os.system("python download_models.py")
    elif choice == "4":
        print("\n退出")
        return 0
    else:
        print("\n无效选项")
        return 1
    
    return 0

if __name__ == "__main__":
    sys.exit(main())
