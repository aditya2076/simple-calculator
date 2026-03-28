try:
    a = int(input("enter the  first number : "))
    b = int(input("enter the second  number : "))

    print("what kind of operation do you want perform . press + for addition \n press - for subtraction \n press * for multiplication")

    o = input(" enter operation : ")
    match o :
        case "+":
            print(f" the reult is : {a+b}")
        case "-":
            print(f" the reult is : {a-b}")
        case "*":
            print(f" the reult is : {a*b}")
        case "/":
            print(f" the reult is : {a/b}")
        case default:
            print(f" their was an error ")

except Exception as e :
    print(" there was an error")
        

