def factorinal(n):
    if(n==1 or n==0):
        return 1
    return  n * factorinal(n-1)

n = int(input("Enter a number:"))
print(f"Factorial is :{factorinal(n)}")