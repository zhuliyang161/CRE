#!/usr/bin/env python
# coding: utf-8

# In[17]:


import pandas as pd  # 用于数据操作
import numpy as np   # 用于数值计算


# In[18]:


data = pd.read_excel('D:/360MoveData/Users/zhu/Desktop/lasso22.xlsx')


# In[19]:



# 显示数据的前五行
print(data.head())

# 检查数据类型
print(data.dtypes)


# In[20]:


# 计算斯皮尔曼相关系数矩阵
correlation_matrix = data.corr(method='spearman')

# 输出相关系数矩阵
print(correlation_matrix)


# In[21]:


# 设置阈值
threshold = 0.9

# 找到高相关性的特征
high_correlation = np.where((correlation_matrix > threshold) & (correlation_matrix != 1.0))

# 创建一个字典，存储高相关性特征的对
high_correlation_pairs = {}
for i in range(len(high_correlation[0])):
    feature1 = correlation_matrix.columns[high_correlation[0][i]]
    feature2 = correlation_matrix.columns[high_correlation[1][i]]
    if feature1 != feature2:
        high_correlation_pairs[(feature1, feature2)] = correlation_matrix.iloc[high_correlation[0][i], high_correlation[1][i]]

print(high_correlation_pairs)


# In[22]:


# 删除高相关的变量
to_drop = set()
for pair in high_correlation_pairs.keys():
    to_drop.add(pair[1])  # 保留第一个特征，删除第二个特征

# 删除特征
data_reduced = data.drop(columns=to_drop)

# 查看处理后的数据集
print(data_reduced.head())


# In[25]:


# 保存处理后的数据集
data_reduced.to_csv('data_reduced.csv', index=False)  # 输出到 'data_reduced.csv'


# In[26]:


data_reduced.to_csv(r'D:/360MoveData/Users/zhu/Desktop/data_reduced.csv', index=False)


# In[ ]:




