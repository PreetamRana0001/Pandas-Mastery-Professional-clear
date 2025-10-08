# pd.merge(df1, df2, on = "column_name", how = "type of join")

import pandas as pd
# customer datframe

df_customer = pd.DataFrame({
    'customerID': [1, 2, 3, 4],
    'name':['Ram', 'Shyam', 'Mohan', 'Sita']
})

# order dataframe
df_order = pd.DataFrame({
    'customerID': [1, 2, 2, 3, 5],
    'orderamount':[100, 200, 300, 400, 500]



})

# inner join

# df_merged = pd.merge(df_customer,df_order,on="customerID", how="inner")
# print("inner join")
# print(df_merged)

# outer join

# df_merged = pd.merge(df_customer,df_order,on="customerID", how="outer")
# print("outer join")
# print(df_merged)


# right join

# df_merged = pd.merge(df_customer,df_order,on="customerID", how="right")
# print("right join")
# print(df_merged)

# # left join

# df_merged = pd.merge(df_customer,df_order,on="customerID", how="left")
# print("left join")
# print(df_merged)