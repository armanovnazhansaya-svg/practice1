
name = input("Enter driver name: ")
km = float(input("Enter distance (km): "))
liters = float(input("Enter fuel consumption (L/100km): "))
price = float(input("Enter fuel price (KZT/L): "))

total_liters = km * liters / 100
total_cost = total_liters * price
cost_per_km = total_cost / km

print()
print("ROAD TRIP SUMMARY")
print("Driver:", name)
print("Distance:", km, "km")
print("Consumption:", liters, "L/100km")  
print("Fuel price:", price, "KZT/L")
print("Litres needed:", total_liters, "L")
print("Fuel cost:", total_cost, "KZT")
print("Cost per km:", cost_per_km, "KZT")

print()
print("Trip longer than 300 km:", km > 300)
print("Fuel cost above 5000 KZT:", total_cost > 5000)