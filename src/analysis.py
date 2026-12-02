#!/usr/bin/env python
# coding: utf-8

# HR Data Analysis

# In[1]:


import pandas as pd 
df = pd.read_csv("../data/employees.csv")
get_ipython().run_line_magic('timeit', 'df["salary"].mean()')
print(df.groupby("department")["salary"].mean())

