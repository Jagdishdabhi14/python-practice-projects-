# print table 
# a = int(input("Enter a number :"))

# for i in range (1,11):
#     print(f"{a} x {i} = {a * i}") 
    

# Sum of natural numbers
# n = int(input("Enter a number:"))
# i = 1
# sum = 0
# while (i<=n):
#     sum+=i
#     i+=1

# print(sum)

'''print this pattern
  *
 ***
*****'''

# n = int(input("Enter a number:"))
# for i in range(1,n+1):
#     print(" "* (n-i),end="")
#     print("*"* (2*i-1),end="")
#     print("")
    
'''print this pattern
    ***
    * *
    ***'''
    
a = 3
for i in range(1,3):
    print("" * (2-i))
    print("*" * (3*i+1))
    print("")
