age = int(input("How old are you? "))
height = int(input("How tall are you in centimeters (cm)? "))

if age > 13:
    if height > 120:
        print("Enjoy the ride!")
    else: 
        print("You aren't allowed to go on the ride sadly")
else: 
    print("You aren't allowed to go on the ride sadly")