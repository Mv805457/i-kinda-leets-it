import pandas as pd

def find_customers(customers: pd.DataFrame, orders: pd.DataFrame) -> pd.DataFrame:
    l=[]
    s=[]
    for i in orders["customerId"]:
        l.append(i)
    for j in customers["id"]:
        if j in l:
            continue
        s.append(j)
    df = pd.DataFrame(columns=["Customers"])
    for i in s:
        t=customers[customers["id"] == i]["name"].iloc[0]
        df.loc[len(df)] = [t]
    return df