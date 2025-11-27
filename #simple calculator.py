#simple calculator.py
print("===simple calculator===")
a=float(input("Enter first number:"))
b=float(input("Enter second number:"))
Operation=input("Enter Operation (+,-,*,/):")
if Operation=="+":
    print("The sum is:",a+b)
elif Operation=="-":
    print("The difference is:",a-b)
elif Operation=="*":
    print("The product is:",a*b)
elif Operation=="/":
    if b!=0:
        print("The quotient is:",a/b)
    else:
        print("Error: Division by zero is not allowed.")
else:
    print("Invalid Operation")


                
