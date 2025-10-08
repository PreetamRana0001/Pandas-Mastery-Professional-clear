import pandas as pd 
data = {
    "time":[1,2,3,4,5,6,7,8,9,10,11],
    "value":[10,20,None,40,50,None,70,80,90,None,110]
}

df = pd.DataFrame(data)
print(df)

print("after interpolation")
df["value"] = df["value"].interpolate(method="linear")
print(df)