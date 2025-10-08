# adding columns to dataframe
import pandas as pd 
data = {
    "name":["ram","sita","bharat","shyam","radhe","mohan","balram","krish"],
    "age":[10,20,30,40,50,60,70,80],
    "salary":[10000,20000,30000,4000,500000,60000,80000,70000]
}
df = pd.DataFrame(data)
print(df)
# adding a new column
df["bonus"] = df['salary'] * .10
print("after adding bonus column")
print(df)

# using insert method to add column at specific location
df.insert(0,"employee_id", [101,102,103,104,105,106,107,108])
print("after adding employee_id column")
print(df)