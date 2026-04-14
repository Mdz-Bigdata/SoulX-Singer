import nltk
import os
import shutil

print("正在修复 NLTK 数据文件...")

# 清除损坏的文件
nltk_data_path = nltk.data.path[0] if nltk.data.path else os.path.expanduser('~/nltk_data')
taggers_path = os.path.join(nltk_data_path, 'taggers')

if os.path.exists(taggers_path):
    print(f"清除损坏的 tagger 文件: {taggers_path}")
    shutil.rmtree(taggers_path)

# 重新下载必要的数据
print("正在下载 NLTK 数据...")
nltk.download('averaged_perceptron_tagger', quiet=False)
nltk.download('cmudict', quiet=False)
nltk.download('punkt', quiet=False)

print("\nNLTK 数据修复完成！")
