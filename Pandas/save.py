import pandas as pd

data = {
    "name":["ram","shyam","ghanshyam"],
    "age":[10,20,30],
    "city":["nagpur","Rishikesh","delhi"]
    }

df = pd.DataFrame(data)
print(df)

# df.to_csv("Output.csv", index=False)
# df.to_excel("output.xlsx",index=False)
df.to_json("output.json",index=False)


