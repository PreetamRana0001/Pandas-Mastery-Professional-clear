import pandas as pd 
data = {
    "name":["ram","Shyam","bharat","shyam","radhe","mohan","balram","krish"],
    "age":[10,None,30,40,50,60,70,80],
    "salary":[10000,None,30000,4000,500000,60000,80000,70000]
}
df = pd.DataFrame(data)
print(df)

# df["salary"] = df["salary"].interpolate(method ='linear')
# print("after interpolation")    
# print(df)

df.interpolate(method ='linear', inplace=True)
print("after interpolation")    
print(df)