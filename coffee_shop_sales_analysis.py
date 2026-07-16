#step 1-import liberaries
import numpy as np
import pandas as pd

# step 2-create numpy array
coffee = np.array(["Espresso", "Latte", "Cappuccino", "Mocha", "Cold Coffee"])
cups_sold = np.array([120, 95, 150, 80, 110])
price = np.array([120, 180, 160, 200, 150])

# step 3- create a pandas dataframe
df = pd.DataFrame({
    "Coffee": coffee,
    "Cups Sold": cups_sold,
    "Price": price
})
print(df)

# step-4 create revenue columns
df["Revenue"] = df["Cups Sold"] * df["Price"]
print(df)

#step 5-average coffie price
print("Average Coffee Price: ₹", np.mean(price))


#step 6-most expensive coffee
highest_price = df[df["Price"] == df["Price"].max()]
print(highest_price)

#step 7-most sold coffiee
best_seller = df[df["Cups Sold"] == df["Cups Sold"].max()]
print(best_seller)

# step 8-Total revenue
print("Total Revenue: ₹", df["Revenue"].sum())

#step 9-final sales report 
print("\n========== COFFEE SHOP SALES REPORT ==========")

print(df)

print("\nMost Sold Coffee")
print(best_seller)

print("\nMost Expensive Coffee")
print(highest_price)

print("\nAverage Coffee Price: ₹", np.mean(price))

print("Total Revenue: ₹", df["Revenue"].sum())
