def yes_no_function():
    rep=input("Do you want to calculate again? (yes/no):").lower()
    if  (rep)=="yes":
        Tap=True
    else:
        Tap=False         
Tap=True
while Tap:
    print("\n╔══════════════════════════════════════╗")
    print("║          🧮  SIMPLE CALCULATOR       ║")
    print("╚══════════════════════════════════════╝")
    num1=int(input("Enter first number:"))
    num2=int(input("Enter secound number:"))
    choice=input("Choose operation (+, -, *, /):")
    if choice=='+':
        print("Sum is:",num1+num2)
        yes_no_function()
    elif choice=='-':
        print("Subtraction is:",num1-num2)
        yes_no_function()
    elif choice=='*':
        print("Multiplication is:",num1*num2)
        yes_no_function()
    elif choice=='/':
        print("Division is:",num1+num2)
        yes_no_function()
    else:
        print("Invalide operator")
        yes_no_function()
    









