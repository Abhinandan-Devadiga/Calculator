try:
    a = int(input("Enter first number : "))
    b = int(input("Enter Second number : "))

    print("What operations do you want to perform.\nPress + for addition.\nPress - for subtraction\nPress * for multiplication\nPress / for division\n")
    
    o = input("Enter Operation :")

    match o:
        case "+":
            print(f"The result is {a + b}")
        case "-":
            print(f"The result is {a - b}") 
        case "*":
            print(f"The result is {a + b}") 
        case "/":
            print(f"The result is {a / b}")
        case default:
            print("Enter Valid operation")

except Exception as e:
    print("Enter valid value of a and b")
