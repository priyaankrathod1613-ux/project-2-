print("welcome to the pattern generator and number analyzer")
print("this program can generate patterns and analyze numbers")

while True:
    print("\nPlease choose an option:")
    print("1. Generate a pattern")
    print("2. analyze a number")
    print("3. Exit:")

    choice = input("enter your choice: ")

    if choice == "1":
        rows = int(input("enter the number ofd rows"))

        if rows <=0:
            print("enter valid number")
            break 

        print("\nPattern:")

        for i in range(1,rows+1):
            for j in range(i):
                print("*",end=" ")
            print()
    elif choice =="2":
        start = int(input("enter the start range"))
        end = int(input("enter the end range:"))

        if end < start:
            print("invalid range:")
            continue
        
        total = 0
        print("\nNumber analysis:")

        for number in range(start, end +1):
            if number % 2 ==0:
                print("Number", number,"is even")
            else:
                print("Number", number,"is odd")

            total = total + number

            if number == 0:
                pass

        print("Sum of numbers from", start, "to", end, "is:", total)

    elif choice =="3":
        print("exiting the program.")
        break
    else:
        print("invalid choice")


