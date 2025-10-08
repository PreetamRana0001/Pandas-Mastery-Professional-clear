import pandas as pd 
data = {
    "name":["ram","sita","bharat","shyam","radhe","mohan","balram","krish"],
    "age":[20,20,30,30,50,50,80,80],
    "salary":[10000,20000,30000,4000,500000,60000,80000,70000]
}
df = pd.DataFrame(data)
print(df)

group = df.groupby(["age","name"])["salary"].sum()
print(group)    