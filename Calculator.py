print("Hi there!")
inp=int(input("Tap 1 for Addition, 2 for Subtraction, 3 for Multiplication and 4 for Divison."))
print("Great! Now we need the values.")
a=int(input("Enter the first value."))
b= int (input("Enter the 2nd value."))
if inp==1:
	add=a+b
	print("Your answer is = " ,add)
elif inp==2:
		sub= a-b
		print("Your answer is = " ,sub)
elif inp==3:
		mulp=a*b
		print("Your answer is = " ,mulp)
elif inp == 4:
    div = a / b
    print("Your answer is =", div)
else:
    print("Invalid choice")
			