while True:
    print("\n========== LOGIC BOX ==========")
    print("select an option ")
    print("1. Generate a pattern ") 
    print("2. Analyze a range of numbers")
    print("3. Exit  ")

    choice = int(input("Enter your choice: "))

    match choice:

        case 3:
            print ("Exiting the program. Good Bye ! ")

            break 
        case 2:
            start = int(input("Enter the start of the range:"))
            end = int(input("Enter the end  of the range:"))

            total =0
            for num in range (start, end +1):
                if num % 2 == 0:
                    print (f"number {num} is even ")

                else:
                    print (f"number {num} is odd ")

                total += num
            print (f"Sum of all number from {start} to {end} is: {total} ")

        case 1:
            rows = int(input("Enter the number of rows for the pattern : "))
            print ("Pattern: ")
            print("*")
            print("**")
            print("***")
            print("****")
            print("***** ")

          
        case _:
            print ("Invalide choice. Plese enter a valid choice .")

