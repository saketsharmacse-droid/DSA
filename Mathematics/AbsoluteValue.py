#You are given an interger n, find the absolute value of the integer n.

N = int(input("Enter the number: "))

if N > 0 :
    print("The Absolute Value of " + str(N) + " is: " + str(N))
else:
    print("The Absolute Value of " + str(N) + " is: " + str(-1*N))