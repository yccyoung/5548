import pandas as pd

# 读取两个文件
esg_df = pd.read_excel('ESG.xlsx')
sentiment_df = pd.read_excel('output_with_sentiment.xlsx')

# 合并数据：以公司名称为键
merged_df = pd.merge(
    esg_df,
    sentiment_df[['Company', 'compound_scaled']],
    left_on='Unnamed: 0',   # ESG 表中的公司名称
    right_on='Company',     # 情感分析表中的公司名称
    how='inner'
)

# 计算 ESG + 情感得分
merged_df['ESG_plus_sentiment'] = merged_df['ESG score'] + merged_df['compound_scaled']

# 使用四分位对公司进行分组
# Q3以上：A+
# Q2-Q3：A-
# Q1-Q2：B+
# Q1以下：B-
q1 = merged_df['ESG_plus_sentiment'].quantile(0.25)
q2 = merged_df['ESG_plus_sentiment'].quantile(0.50)
q3 = merged_df['ESG_plus_sentiment'].quantile(0.75)

def classify(score):
    if score >= q3:
        return 'A+'
    elif score >= q2:
        return 'A-'
    elif score >= q1:
        return 'B+'
    else:
        return 'B-'

# 添加分类列
merged_df['Rating'] = merged_df['ESG_plus_sentiment'].apply(classify)

# 可选：导出所需列
final_df = merged_df[['Company', 'ESG score', 'compound_scaled', 'ESG_plus_sentiment', 'Rating']]
final_df.to_excel('ESG_plus_sentiment_with_rating.xlsx', index=False)

print("处理完成，结果已保存为 'ESG_plus_sentiment_with_rating.xlsx'")
