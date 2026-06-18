while True:
    a = float(input("Enter first number: "))
    b = float(input("Enter second number: "))
    op = input("Enter operation: ")

    if op == "+":
        print(a + b)
    elif op == "-":
        print(a - b)
    elif op == "*":
        print(a * b)
    elif op == "/":
        if b != 0:
            print(a / b)
        else:
            print("can't divide by zero")
    else:
        print("unknown operation")

    cont = input("Do you want to continue? (y/n): ")
    cont = cont.lower()

    if cont not in ("y", "yes"):
        break