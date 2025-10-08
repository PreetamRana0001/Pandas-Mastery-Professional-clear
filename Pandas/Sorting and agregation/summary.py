# df["colimn_name"].mean()
# df["colimn_name"].sum()
# df["colimn_name"].min()
# df["colimn_name"].max()# sorting data frame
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

avg_salary = df["salary"].mean()
print(avg_salary)