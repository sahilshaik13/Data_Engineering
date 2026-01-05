print("*** Meal Recommendation Expert System ***") 
 
# Collect user inputs 
time_of_day = input("Enter time of day (morning/afternoon/evening/night): ").lower() 
hunger = input("Hunger level (low/medium/high): ").lower() 
diet = input("Diet type (veg/nonveg): ").lower() 
health = input("Preference (healthy/normal): ").lower() 
 
recommendation = "No suitable recommendation" 
 
# Apply rules 
if time_of_day == "morning" and diet == "veg" and health == "healthy": 
    recommendation = "Oats + Fruits" 
elif time_of_day == "morning" and diet == "nonveg": 
    recommendation = "Egg omelette + Toast" 
 
elif time_of_day == "afternoon" and hunger == "high" and diet == "veg": 
    recommendation = "Veg Thali" 
elif time_of_day == "afternoon" and hunger == "high" and diet == "nonveg": 
    recommendation = "Chicken Curry + Rice" 
 
elif time_of_day == "evening" and health == "healthy": 
    recommendation = "Sprouts Salad" 
elif time_of_day == "evening" and hunger == "low": 
    recommendation = "Tea + Biscuits" 
 
elif time_of_day == "night" and diet == "veg": 
    recommendation = "Chapati + Dal" 
elif time_of_day == "night" and diet == "nonveg": 
    recommendation = "Grilled Chicken + Soup" 
 
elif hunger == "low" and health == "healthy": 
    recommendation = "Fruit Bowl" 
elif hunger == "high" and health == "normal": 
    recommendation = "Burger / Biryani" 
 
print("\n*** Recommendation ***") 
print("Suggested Meal:", recommendation) 