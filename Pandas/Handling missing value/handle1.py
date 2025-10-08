# fillna()
# fillna[value, inplace = true/false]
import pandas as pd 
data = {
    "name":["ram",None,"bharat","shyam","radhe","mohan","balram","krish"],
    "age":[10,None,30,40,50,60,70,80],
    "salary":[10000,None,30000,4000,500000,60000,80000,70000]
}
df = pd.DataFrame(data)
print(df)

# df.fillna(0,inplace= True ) # fill missing values with 0
# print("after filling missing values with 0")
# print(df)

df["age"].fillna(df["age"].mean(), inplace= True ) # fill missing values with mean of age column
print("after filling missing values with mean of age column")
print(df)
df["salary"].fillna(df["salary"].mean(), inplace=True ) # fill missing values with mean of salary column
print("after filling missing values with mean of age column")
print(df)