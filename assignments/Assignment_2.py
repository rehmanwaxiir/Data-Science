"""
Restaurant Menu and Sales Analysis.
"""
import pandas as pd

# Create a dataframe for products 
products=pd.DataFrame({
    "product_ID":[1,2,3,4,5,6],
    "product_name":["Chicken karhahi","Beef Theka","Daal mash","Alu gosht","Penda","Max Sabzi"],
    "Catagory":["Chicken","Beef","Dall","sabzi+meat","Traditional Food","Sbzi"],
    "Unit_price":[1600,650,200, 400,500,360]
})
print(products)
# Create dataFrame for orders
orders=pd.DataFrame({
    "order_id":[11,12,13,14,15,16],
    "product_ID":[1,2,3,4,5,6],
    "quantity":[40,33,42,50,25,20],
    "discount":[0.13,.2,0,.24,0.2,0],
    "status":["completed","pending","completed","completed","cancelled","pending"]
})
print(orders)
Filter_order=orders[orders["status"]=="completed"].copy()
Filter_order1=orders[orders["status"]=="pending"].copy()
print(Filter_order)
print(Filter_order1)
merged=pd.merge(Filter_order, products, on="product_ID",how="left")
print(merged)
# Victorized calcultion for net Revenue
merged["Gross_revenue"]=merged["quantity"]*merged["Unit_price"]
merged["net_revenue"]=merged["Gross_revenue"]*(1-merged["discount"])

# Group by catogry and summary
catagory_kips=merged.groupby("Catagory").agg(
    total_orders=("order_id","count"),
    sold=("quantity","sum"),
    total_gross_revenue=("Gross_revenue", "sum"),
    average_gross_revenue=("Gross_revenue", "mean"),
        total_net_revenue=("net_revenue", "sum"),
        average_net_revenue=("net_revenue", "mean")
    
).round(2).reset_index()
catagory_kips=catagory_kips.sort_values(by="total_gross_revenue",ascending=False)

print("===Merge Transactions===")
print(merged[["order_id","product_name","Catagory","quantity","net_revenue"]])
print("===Catagory  Summary")
print(catagory_kips)

