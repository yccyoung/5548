import pandas as pd
import torch
from transformers import AutoTokenizer, AutoModelForSequenceClassification
from scipy.special import softmax
from sklearn.preprocessing import MinMaxScaler

# 加载 FinBERT 模型和 tokenizer（来自yiyanghkust/finbert-tone）
model_name = "yiyanghkust/finbert-tone"
tokenizer = AutoTokenizer.from_pretrained(model_name)
model = AutoModelForSequenceClassification.from_pretrained(model_name)

# 读取 Excel 文件
file_path = "sentiment.xlsx"  # 修改为你的文件名
df = pd.read_excel(file_path)

# 确保 'Comment' 列存在
if 'Comment' not in df.columns:
    raise ValueError("Excel 文件中未找到 'Comment' 列")

# 定义函数：使用 FinBERT 得到情感得分（compound 替代）
def get_finbert_score(text):
    inputs = tokenizer(text, return_tensors="pt", truncation=True, padding=True, max_length=512)
    with torch.no_grad():
        outputs = model(**inputs)
    probs = softmax(outputs.logits.numpy()[0])
    # FinBERT 返回三个标签：[negative, neutral, positive]
    # 自定义 compound 得分：positive - negative（类似 VADER）
    compound = float(probs[2]) - float(probs[0])
    return compound

# 计算 compound_raw 分数（可能需要几分钟）
df['compound_raw'] = df['Comment'].astype(str).apply(get_finbert_score)

# 将 compound 分数从 [-1, 1] 缩放到 [-10, 10]
scaler = MinMaxScaler(feature_range=(-10, 10))
df['compound_scaled'] = scaler.fit_transform(df[['compound_raw']])

# 保存结果
df.to_excel("output_with_sentiment.xlsx", index=False)
