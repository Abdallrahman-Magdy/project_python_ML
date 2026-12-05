#project 
import numpy as np 
import matplotlib.pyplot as plt
import pandas as pd 
from datetime import datetime
df=pd.read_excel("Pandas_Practice_Dataset.xlsx")
#pd.set_option('display.max_rows',None)
#pd.set_option('display.max_columns',None)
#pd.set_option('display.width',None)
# print(df)
# print(df.shape)
# print(df.info())
# print(df.describe(include='all').T)
# print(df.nunique())


df.columns = df.columns.str.strip().str.lower()

print(df['quantity'])


text_cols = ["status", "saleschannel", "paymentmethod"]

for i in text_cols:
    df[i] = df[i].astype(str).str.strip()
    df[i] = df[i].replace("nan", np.nan)
    df[i] = df[i].str.title()
#print(df)
df["orderdate"] = pd.to_datetime(df["orderdate"], errors="coerce")
#print(df["orderdate"])
df["quantity"] = pd.to_numeric(df["quantity"],errors='coerce').astype("Int64")
#print(df["quantity"])
df["unitprice"] =pd.to_numeric(df["unitprice"],errors='coerce')
#print(df["unitPrice"])
df["unitprice"] =df.groupby("paymentmethod")["unitprice"].transform(lambda x :x.fillna(x.median()))
print(df['unitprice'])
df["unitprice"]= df["unitprice"].fillna(df["unitprice"].median())
df = df.dropna(subset=["orderdate", "unitprice"])
print(df)
# df['UnitPrice'].ffill()
# df['UnitPrice'].bfill()

dup_order_id=df[df.duplicated(subset=['orderid'],keep=False)]
#df=df.drop_duplicates(subset=['orderid'])
df["total"]=df["discount"] * df["totalbeforediscount"].round(2)
df["order_year"]=df["orderdate"].dt.year
#print(df["order_year"])
df["order_month"]=df["orderdate"].dt.to_period("M")
#print(df["order_month"])
df["uorderdate"]=df["orderdate"].dt.date
#print(df["uorderdate"])
cat_rev=df.groupby("saleschannel").agg(revenue=("total","sum"),items=("quantity","sum")).sort_values("revenue",ascending=False)
#print(cat_rev)
pro_rev=df.groupby("paymentmethod").agg(revenue=("total","sum"),items=("quantity","sum")).sort_values("revenue",ascending=False).head(3)
#print(pro_rev)
monthly_rev=df.groupby("order_month").agg(month_rev=("total","sum")).reset_index()
#print(monthly_rev)
daily_rev=df.groupby("uorderdate").agg(day_rev=("total","sum")).reset_index()
#print(daily_rev)
pn=df["paymentmethod"].value_counts().reset_index()
#print(pn)
st = df["status"].value_counts()
print(st)
###########  Matblitlab   #####################
plt.figure(figsize=(8,5))
# plt.bar(cat_mev["ca"])
plt.title("Renenme by categry")
plt.ylabel("revenue")
plt.tight_layout()
plt.show()
plt.figure(figsize=(10,5))
plt.plot(daily_rev["uorderdate"], daily_rev["day_rev"])
plt.xticks(rotation=45) # تجنب تداخل التاريخ مع بعض 
plt.title("dail revenum")
plt.xlabel("Data")
plt.ylabel("Revenum")
plt.show()
df.to_excel("ecommers_order_test.xlsx",index=False)
cat_rev.to_csv("report_of_categry.csv")