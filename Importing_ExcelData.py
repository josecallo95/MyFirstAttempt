import pandas as pd
file=r"C:\Users\joscallo\Desktop\Import\Penalties.xlsx"
xls=pd.ExcelFile(file)
print(xls.sheet_names)

df=xls.parse("Tab")
print(df)

