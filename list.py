friends = ["abhi" , "rohan" , 20 , "orange" ]
print(friends[0])
friends[0] = "Grapes" #unlike strings lists are changable
print(friends[0]) 
print(friends[1:3])

#list methods
friends.append("Harry")
print(friends)

l1 = [1,54,87,654,10,4,5,777,212]
#l1.sort()
# l1.reverse()
# l1.insert(3,55555) #insert item in index 3 
print(l1.pop(3))
print(l1)