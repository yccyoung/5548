import pandas as pd

# 读取 ESG 数据
esg_df = pd.read_excel('ESG.xlsx')

# 计算四分位数
q1 = esg_df['ESG score'].quantile(0.25)
q2 = esg_df['ESG score'].quantile(0.50)
q3 = esg_df['ESG score'].quantile(0.75)

# 定义分类函数
def classify_esg(score):
    if score >= q3:
        return 'A+'
    elif score >= q2:
        return 'A-'
    elif score >= q1:
        return 'B+'
    else:
        return 'B-'

# 应用分类函数
esg_df['Rating'] = esg_df['ESG score'].apply(classify_esg)

# 保存为新的 Excel 文件（可选）
esg_df.to_excel('ESG_with_rating.xlsx', index=False)

print("处理完成，已保存为 'ESG_with_rating.xlsx'")
