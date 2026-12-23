from pathlib import Path
import numpy as np
import pandas as pd

def build_data(rows=1800,seed=42):
    rng=np.random.default_rng(seed)
    dates=pd.date_range("2024-01-01","2025-12-31",freq="D")
    products={"Electronics":["Headphones","Smart Watch","Keyboard"],"Home & Kitchen":["Mixer","Cookware Set","Lamp"],"Fashion":["Sneakers","Backpack","Jacket"],"Beauty":["Skincare Kit","Hair Dryer","Perfume"],"Sports":["Yoga Mat","Running Shoes","Dumbbells"]}
    categories=list(products)
    records=[]
    for i in range(rows):
        cat=rng.choice(categories); price=float(rng.integers(400,12000)); qty=int(rng.integers(1,6)); discount=float(rng.choice([0,.05,.1,.15,.2]))
        sales=round(price*qty*(1-discount),2); profit=round(sales*float(rng.uniform(.12,.42)),2)
        records.append([f"ORD-{i+1:05d}",rng.choice(dates),rng.choice(["North","South","East","West","Central"]),cat,rng.choice(products[cat]),rng.choice(["Consumer","Corporate","Small Business"]),qty,discount,sales,profit])
    folder=Path(__file__).parent/"data"; folder.mkdir(exist_ok=True)
    path=folder/"sales_data.csv"
    pd.DataFrame(records,columns=["order_id","order_date","region","category","product","segment","quantity","discount","sales","profit"]).to_csv(path,index=False)
    return path
if __name__=="__main__": print(build_data())
