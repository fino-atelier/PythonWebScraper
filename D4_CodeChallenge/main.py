while True:
    a = int(input("Choose a number: "))
    b = int(input("Choose another one: "))
    op = input("Choose an operation.\nOptions are: + - * /.\nWrite \"exit\" to finish.")
    if op == "+":
        print(f"Result: {a+b}")
    elif op == "-":
        print(f"Result: {a-b}")
    elif op == "*":
        print(f"Result: {a*b}")
    elif op == "/":
        print(f"Result: {a/b}")
    elif op == "exit":
        break
    else:
        print("Operator Mismatch")