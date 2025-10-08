# sorting data frame
# sorting data in one column
# df.sort_values(by="Column_name",True/False inplace=True)

import pandas as pd 
data = {
    "name":["ram","amar","bharat","shyam","radhe","mohan","balram","krish"],
    "age":[10,45,40,65,50,60,58,80],
    "salary":[10000,35000,30000,88000,500000,25100,80000,70000]
}
df = pd.DataFrame(data)
print(df)

df.sort_values(by="age", ascending=True, inplace=True)
print("after sorting age column in ascending order")
print(df)