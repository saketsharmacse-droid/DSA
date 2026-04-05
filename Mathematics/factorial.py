N = int(input("Enter the number: "))
def fact(N):
    if N == 0:
        return 1
    return N * fact(N - 1)

print("The Factorial of " + str(N) + " is: " + str(fact(N)))