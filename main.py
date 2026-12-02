print("Welcome to the Pattern Generator and Number Analyzer")

print("\nSelect an option:")
print("1. Generate a pattern")
print("2. Analyze a Range of Numbers")
print("3. Exit")

choice =int(input("Enter your choice:"))

if choice == 1:
    n=int(input("Enter the number of rows for the pattern: "))
    for i in range(1, n+1):
        for j in range(1, i+1):
            print("*", end=" ")
        print()

elif choice ==2:
    start_num=int(input("Enter the start of the range: "))
    end_num=int(input("Enter the end of the range: "))
    sum_all= 0
    for num in range(start_num, end_num+1):
        if num % 2== 0:
            print(f"Number {num} is even")
        else:
            print(f"Number {num} is odd")
        sum_all += num

    print(f"Sum of all numbers from {start_num} to{end_num} is:{sum_all}")

elif choice ==3:
    print("Exiting the program. Goodbye!")

else:
    print("Enter number between 1 , 2, 3") 




      


