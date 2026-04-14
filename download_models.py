import os
from modelscope import snapshot_download

os.makedirs('pretrained_models', exist_ok=True)

print("正在下载 SoulX-Singer 模型...")
try:
    model_dir = snapshot_download(
        'Soul-AILab/SoulX-Singer',
        cache_dir='pretrained_models',
        local_dir='pretrained_models/SoulX-Singer'
    )
    print(f"模型已下载到: {model_dir}")
except Exception as e:
    print(f"下载模型时出错: {e}")
    print("请确保网络连接正常，或手动从 Hugging Face 下载模型")

print("\n正在下载预处理模型...")
try:
    preprocess_dir = snapshot_download(
        'Soul-AILab/SoulX-Singer-Preprocess',
        cache_dir='pretrained_models',
        local_dir='pretrained_models/SoulX-Singer-Preprocess'
    )
    print(f"预处理模型已下载到: {preprocess_dir}")
except Exception as e:
    print(f"下载预处理模型时出错: {e}")
    print("请确保网络连接正常，或手动从 Hugging Face 下载模型")
