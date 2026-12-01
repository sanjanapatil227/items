items=["shoes","clothes","smartphone","smartwatch","Bluetooth  speaker"]
total=0
for item in items:
    price=float(input("Price of "+ item +":"))
    total+=price
    print(item,"Total price:Rs.",total)