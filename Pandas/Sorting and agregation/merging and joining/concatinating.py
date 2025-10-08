import pandas as pd
# customer datframe

df_region1 = pd.DataFrame({
    'customerID': [1, 2],
    'name':['Ram', 'Shyam']
})

df_region2 = pd.DataFrame({
    'customerID': [ 3, 4],
    'name':['Mohan', 'Sita']

})


# concatinating two dataframe

#horizontal concatination


df_concat = pd.concat([df_region1,df_region2], axis = 1 ,ignore_index=True)
print("after concatinating two dataframe")
print(df_concat)


#vertical concatination


df_concat = pd.concat([df_region1,df_region2], axis = 0 ,ignore_index=True)
print("after concatinating two dataframe")
print(df_concat)