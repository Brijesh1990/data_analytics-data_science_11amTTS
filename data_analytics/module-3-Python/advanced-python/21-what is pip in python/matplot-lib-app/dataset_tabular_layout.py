import matplotlib.pyplot as plt
import pandas as pd 
# create a dataFrames(its provides default id) via pandas 
data={
    
    "name":["meet","smith","dev","priyanshu","mansi","ajay","rushi","astha"],
    "age":[25,21,22,22,23,21,19,22],
    "salary":[25500,21500,22500,23500,21500,19500,25950,25890]
    
}

# create a tabular layout pandas 
df=pd.DataFrame(data)
print(df)
# statistics calculations 
print("==================max salary=========================")
print("max salary is :",df["salary"].max())

print("==================min salary=========================")
print("min salary is :",df["salary"].min())

print("==================sum salary=========================")
print("sum of  salary is :",df["salary"].sum())

print("==================everage salary=========================")
print("Average salary is :",df["salary"].mean())

# visualizations via matplot lib 

plt.title("employee salary management systems")
plt.pie(
    df["salary"],
    labels=df["name"],
    colors=["red","green","orange","blue","yellow","purple","brown","white"],
    autopct="%1.1f%%"
    
)

# show the chart
plt.show()
