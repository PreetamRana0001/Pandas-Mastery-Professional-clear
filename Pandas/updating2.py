import pandas as pd 
data = {
    "name":["ram","sita","bharat","shyam","radhe","mohan","balram","krish"],
    "age":[10,20,30,40,50,60,70,80],
    "salary":[10000,20000,30000,4000,500000,60000,80000,70000]
}
df = pd.DataFrame(data)
print(df)

# update value in dataframe
df['salary'] = df["salary"] * 1.05
print(df)