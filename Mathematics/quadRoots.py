#Given a quadratic equation  ax2 + bx + c = 0, You have to find its roots. If the equation has real roots, then return floor value of each root in decreasing order, If the roots are imaginary return -1, the driver code will print Imaginary.

a,b,c = map(int, input("Enter the Values of a,b,c: ").split())

d = (b ** 2) - 4*a*c

if d >= 0:
    print("The Roots are: ", (-1*b - (d**0.5)/2*a) , (-1*b + (d**0.5)/2*a)  )   
else:
    print(-1)
        