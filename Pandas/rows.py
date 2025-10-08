#  Head(), tail()
# heaad()  5
import pandas as pd
import pandas as pd
# read datafrom csv file into a dataframe
df = pd.read_csv("sales_data_sample.csv",encoding="latin1")
# df = pd.read_excel("SampleSuperstore.xlsx")
# df = pd.read_json("sample_Data.json")
print("print 10  first row")
print(df.head(10))
print("print 10  last row")
print(df.tail(10))