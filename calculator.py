num1=float(input("enter the first number:"))
num2=float(input("enter the second number:"))
operator=input("choose an operator(+,-,*,/):")

results=("")

if operator=='+':
    results=num1 + num2
    print(f"{results}")
elif operator=='-':
    results=num1-num2
    print(f"{results}")
elif operator=='*':
    results=num1*num2
    print(f"{results}")
elif operator=='/':
    if num2==0:
        results=num1/num2
    print("error:you can't divide by zero")