import matplotlib.pyplot as plt 
import pandas as pd 
import openpyxl
# read a excel data 
df=pd.read_excel("expense.xlsx", engine="openpyxl")
print(df)