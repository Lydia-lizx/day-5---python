temp = int(input("Enter the temperature in Celsius: "))
if temp < 20:
    outfit = "jacket"
    print("it is a cold day, you should wear a", outfit)
else:
    outfit = "t-shirt"
    print("it is a warm day, you should wear a", outfit)
is_raining = input("Is it raining? (yes/no): ").strip().lower()
if is_raining == "yes":
    print("Don't forget to take an umbrella!")
wind_speed = int(input("Enter the wind speed in km/h: "))
if wind_speed > 30:
    need_windbreaker = True
    print("its a windy day, you should consider wearing a windbreaker.")
else:
    need_windbreaker = False
    print("the wind speed is moderate, you may not need a windbreaker.")
has_puddles = input("Are there puddles on the ground? (yes/no): ").strip().lower()
if has_puddles == "yes":
    shoes = "boots"
    print("Be careful of puddles, wear", shoes)
else:
    shoes = "sneakers"
    print("No puddles, you can wear", shoes)

print("")
print("weather check complete")
print("weather outfit picker ")
print("temperature:", temp, "°C")
print("outfit:", outfit)
print("raining:", is_raining)         
print("wind speed:", wind_speed, "km/h")
print("need windbreaker:", need_windbreaker)
print("puddles:", has_puddles)
print("shoes:", shoes)