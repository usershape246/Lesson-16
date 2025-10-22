#Activity #1:
try:
    num = int(input("Enter a number: "))
    print("Your number is:",num)
except ValueError as ve:
    print(ve)

try:
    num = int(input("Enter a number: "))
    print("Your number is:",num)
except:
    print("Write the damn number! :{")

#Activity #2:
try:
    num1 = int(input("Enter a number: "))
    num2 = int(input("Enter a number: "))
    t = num1/num2
    print(t)
except ZeroDivisionError:
    print("Numbers if divided by 0 equal error")
except:
    print("Wrong input")
finally:
    print("This code will now end")

#Activity #2:
valid = False
while not valid:
    try:
        n = int(input("Enter a number: "))
        while n % 2 == 0:
            print("Bye")
        valid = True
    except:
        print("Ok")
