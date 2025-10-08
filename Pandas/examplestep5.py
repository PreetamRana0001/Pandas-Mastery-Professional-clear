import pandas as pd 
data = {
    "name":["ram","sita","bharat","shyam","radhe","mohan","balram","krish"],
    "age":[10,20,30,40,50,60,70,80],
    "salary":[10000,20000,30000,4000,500000,60000,80000,70000]
}

df = pd.DataFrame(data)
print("sample DataFrame")
print(df)
print("name (singlecolumn return series)")
Name = df['name']
print(Name)

# selecting multiple columns

subset = df[["name","salary"]]
print(subset)