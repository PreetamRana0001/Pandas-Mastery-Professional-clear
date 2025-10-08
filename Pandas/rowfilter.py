import pandas as pd 
data = {
    "name":["ram","sita","bharat","shyam","radhe","mohan","balram","krish"],
    "age":[10,20,30,40,50,60,70,80],
    "salary":[10000,20000,30000,4000,500000,60000,80000,70000]
}
df = pd.DataFrame(data)

high_salary = df[df["salary"]> 40000]
print("salary greater than 40000")
print(high_salary)

# filtering rows salaray > 40000 & age >30

filtered = df[(df["age"]> 30) & (df["salary"]>40000)]
print(f"employee list age >30 + salary >40000")
print(filtered)

# using or conditon

filtered_or = df[(df["age"]> 30) | (df["salary"]>40000)]
print(f"employee list age > 30 + salary >40000")
print(filtered_or)           