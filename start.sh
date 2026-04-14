#!/bin/bash

# SoulX-Singer 项目启动脚本

# 颜色设置
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
NC='\033[0m' # No Color

echo -e "${GREEN}==============================================${NC}"
echo -e "${GREEN}     SoulX-Singer 项目启动${NC}"
echo -e "${GREEN}==============================================${NC}"
echo ""

# 检查虚拟环境
if [ ! -d "soulx-env" ]; then
    echo -e "${YELLOW}虚拟环境不存在，正在创建...${NC}"
    python3.12 -m venv soulx-env
fi

# 激活虚拟环境
echo -e "${GREEN}激活虚拟环境...${NC}"
source soulx-env/bin/activate

# 设置 Hugging Face 国内镜像源
echo -e "${GREEN}配置 Hugging Face 镜像源...${NC}"
export HF_ENDPOINT=https://hf-mirror.com
echo "  ✓ 设置 HF_ENDPOINT = $HF_ENDPOINT"

# 检查并修复 NLTK 数据
echo -e "${GREEN}检查 NLTK 数据...${NC}"
python -c "
import nltk
try:
    nltk.data.find('taggers/averaged_perceptron_tagger')
    nltk.data.find('corpora/cmudict')
    nltk.data.find('tokenizers/punkt')
    print('NLTK 数据已就绪')
except:
    print('正在下载 NLTK 数据...')
    nltk.download('averaged_perceptron_tagger', quiet=True)
    nltk.download('cmudict', quiet=True)
    nltk.download('punkt', quiet=True)
    print('NLTK 数据下载完成')
"

# 检查模型是否存在
MODEL_DIR="pretrained_models/SoulX-Singer"
PREPROCESS_MODEL_DIR="pretrained_models/SoulX-Singer-Preprocess"

if [ ! -d "$MODEL_DIR" ] || [ ! -d "$PREPROCESS_MODEL_DIR" ]; then
    echo -e "${YELLOW}==============================================${NC}"
    echo -e "${YELLOW}注意：预训练模型尚未下载！${NC}"
    echo -e "${YELLOW}==============================================${NC}"
    echo ""
    echo "请按以下步骤下载模型："
    echo ""
    echo "方法 1：使用 Hugging Face Hub"
    echo "  hf download Soul-AILab/SoulX-Singer --local-dir pretrained_models/SoulX-Singer"
    echo "  hf download Soul-AILab/SoulX-Singer-Preprocess --local-dir pretrained_models/SoulX-Singer-Preprocess"
    echo ""
    echo "方法 2：使用 ModelScope（推荐国内用户）"
    echo "  python download_models.py"
    echo ""
    echo "方法 3：手动下载"
    echo "  访问 https://huggingface.co/Soul-AILab/SoulX-Singer"
    echo "  访问 https://huggingface.co/Soul-AILab/SoulX-Singer-Preprocess"
    echo ""
    read -p "是否现在尝试使用 ModelScope 下载模型？(y/n): " download_choice
    if [[ "$download_choice" == "y" || "$download_choice" == "Y" ]]; then
        echo -e "${GREEN}正在下载模型...${NC}"
        python download_models.py
    fi
fi

echo ""
echo -e "${GREEN}==============================================${NC}"
echo "请选择要启动的服务："
echo "1. WebUI - 歌声合成 (Singing Voice Synthesis)"
echo "2. WebUI - 歌声转换 (Singing Voice Conversion)"
echo "3. 退出"
echo -e "${GREEN}==============================================${NC}"
read -p "请输入选项 (1-3): " choice

case $choice in
    1)
        echo -e "${GREEN}启动歌声合成 WebUI...${NC}"
        python webui.py
        ;;
    2)
        echo -e "${GREEN}启动歌声转换 WebUI...${NC}"
        python webui_svc.py
        ;;
    3)
        echo -e "${RED}退出${NC}"
        exit 0
        ;;
    *)
        echo -e "${RED}无效选项，退出${NC}"
        exit 1
        ;;
esac
