def isUpper(value):
    for i in value:
        if i.isupper():
            return True
    return False

def isLower(low):
    for i in low:
        if i.islower():
            return True
    return False

def specChar(string):
    new_string = string.replace(" ","")
    if new_string.isalnum():
        return False
    return True

def isnum(numbers):
    for i in numbers:
        if ord(i) >= 48 and ord(i) <= 57:
            return True
    return False

def passStrengthCheck():
    print("|| PASSWORD STRENGTH CHECKER ||")
    
    while True:
        password = input("Enter your password : ")
        length = len(password)

        if length < 8:
            print("Password length must be greater than 8 !!")
        elif isUpper(password) and isLower(password) and isnum(password) and specChar(password):
            print("STRONG PASSWORD") 
            print("Your password is secured")   
            break       
        elif not isLower(password) :
            print("Password strength : Medium")
            print("Add atleast one lowercase letter")
        elif not isUpper(password) :
            print("Password strength : Medium")
            print("Add atleast one uppercase letter")
        elif not specChar(password):
            print("Password strength : Medium")
            print("Add atleast special character")
        elif not isnum(password):
            print("Password strength : Medium")
            print("Add atleast one digit")
        else:
            print("Weak password")

passStrengthCheck()