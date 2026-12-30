# logical operator = evaluate multiple conditions (or, and, not)
#                    or = at least one condition must be True
#                    and = both condition must be True
#                    not = inverts the condition (not False, not True)

temp = 25
is_raining = False

if temp > 35 or temp < 0 or is_raining:
    print("The outdoor event is cancelled")
else:
    print("The outdoor event is still scheduled")

temp1 = 38
temp2 = -5
is_sunny = False

if temp1 >= 30 and is_sunny:
    print("It is HOT outside 🥵🥵")
    print("It is SUNNY ☀️")
elif temp2 <= 0 and is_sunny:
    print("It is COLD ouside 🥶")
    print("It is SUNNY ☀️")
elif 26 > temp1 > 0 and is_sunny:
    print("It is WARM outside 😊")
    print("It is SUNNY ☀️")
elif temp1 >= 30 and not is_sunny:
    print("It is HOT outside 🥵🥵")
    print("It is CLOUDY ☁️")
elif temp2 <= 0 and not is_sunny:
    print("It is COLD ouside 🥶")
    print("It is CLOUDY ☁️")
elif 26 > temp1 > 0 and not is_sunny:
    print("It is WARM outside 😊")
    print("It is CLOUDY ☁️")

