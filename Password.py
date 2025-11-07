# Password Strength Criteria
# 1. Weak Password
# . Less than 8 characters OR
# · Missing uppercase letters, numbers, or special characters
# 2. Moderate Password
# . At least 8 characters
# · Contains letters (uppercase and lowercase)
# · Missing either a number or a special character
# 3. Strong Password
# . At least 8 characters
# · Contains both uppercase and lowercase letters
# · Contains at least one number
# . Contains at least one special character
Password=input("Enter the password:")
lenpassword=len(Password)>=8
hasupper=False
haslower=False
hasdigit=False
hasspecials=False
for char in Password:
    if "A"<=char<="Z" or hasupper==True:
        hasupper=True
    if "a"<=char<="z" or haslower==True:
        haslower=True
    if  '0' <= char <= '9'  or hasdigit==True:
        hasdigit=True
specials = "!@#$%^&*()-_=+[]{}|;:'\",.<>?/`~"
for char in Password:
    if char in specials:
        hasspecials=True
        break
def strong_password():
            if lenpassword==True and hasdigit==True and haslower==True and hasupper==True and hasspecials==True:
                print("Strong password.")
               
               
def moderate_password():
            if (lenpassword==True and haslower==True and hasupper==True and ( hasdigit==True or hasspecials==True)):
                print("Moderate password.")
               
                
def weak_password():
            if (lenpassword==False) or (hasdigit==False and haslower==False and hasupper==False) or hasspecials==False:
                print("Weak password.")
def password_1():
    Tap=True
    if Tap:
        strong_password()
    elif Tap:
        moderate_password()
    elif Tap:
          weak_password()
        
password_1()


