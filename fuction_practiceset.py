# Find greatest of 2 number
def greatest(a,b,c):
    if(a>b and a>c):
        return a
    elif(b>a and b>c):
        return b
    elif(c>a and c>b):
        return c 

a=10
b=600
c=5
print(greatest(a,b,c))

# Sum of n natural numbers
def sum(n):
    if (n==1):
        return 1
    return sum(n-1) + n
    
print(sum(5))