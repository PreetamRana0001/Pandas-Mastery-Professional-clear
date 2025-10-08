import pandas as pd
# read datafrom csv file into a dataframe
# df = pd.read_csv("sales_data_sample.csv",encoding="latin1")
# df = pd.read_excel("SampleSuperstore.xlsx")
df = pd.read_json("sample_Data.json")
print("display the info of data set")
print(df.info())
data = {
    "name":["ram","shyam","ghanshyam"],
    "age":[10,20,30],
    "city":["nagpur","Rishikesh","delhi"]
    }
df1 = pd.DataFrame(data)
print("display the info of data set")
print(df1.info())