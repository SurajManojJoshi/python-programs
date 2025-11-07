import random
z=random.randint(1,100)#Random guess number.
while True:
    choice=int(input("Enter ur choice between the 1-100:"))
    if choice>z:
        print("Too high! Try again.")
    elif choice<z:
        print("Too low! Try again.")
    else:
        print("you are matched and that number guessed is:",z)
        break

