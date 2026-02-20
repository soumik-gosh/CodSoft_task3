num1 = int(input("Enter First Number: "))
num2 = int(input("Enter Second Number: "))

print("\n Choose Operatin:")
print("1. Adition(+)")
print("2. Subtraction(-)")
print("3. Multiplication(*)")
print("4. Divion(/)")

choice = input("Enter your choice(1/2/3/4): ")

if choice == '1':
    result= num1 + num2
    print("result:",result)
elif choice == '2':
    result= num1 - num2 
    print("result:",result)
elif choice == '3':
    result= num1 * num2
    print("result:",result)
elif choice == '4':
   if  num2 != 0:
    result = num1 / num2
    print("result:",result)
   else:
        print("Error! DIVION by zero is not allowed.")
else:
    print("Invalid choice.Please select a valid operatin")       
