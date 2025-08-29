def hotel_cost(days):
    return 140 * days
    
def plane_ride_cost(city):
    if "Dhaka" == city:
        return 1000
    if "Rajshahi" == city:
        return 500
    if "Chattogram" == city:
        return 750
    if "Rangpur" == city:
        return 500

def rental_car_cost(days):
    if days > 7:
        return 40 * days - 50
    if days >= 3:
        return 40 * days - 20
    else:
        return 40 * days

def trip_cost(city, days, nights, spending_money):
    return rental_car_cost(days) + hotel_cost(nights) + plane_ride_cost(city) + spending_money

print("\nCost of car rental:", rental_car_cost(4))
print("Cost of hotel:", hotel_cost(7))
print("Cost of plane ride:", plane_ride_cost("Dhaka"))
print("Spending Money:", 500)

print("\nTotal Cost of Trip:", trip_cost("Dhaka", 4, 7, 500), "\n")
