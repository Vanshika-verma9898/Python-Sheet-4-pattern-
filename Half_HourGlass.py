# * * * * * 
# * * * * 
# * * * 
# * * 
# * 
# * * 
# * * * 
# * * * * 
# * * * * *
 
n = 5
for i in range(0,n):
    for j in range(0,n-i):
        print("*", end=" ")
    print()

n = 5
for i in range(1,n+1):
    for j in range(0,i):
        if(i == 1 and j == 0):
            continue
        print("*", end=" ")
    if(i == 1 and j == 0):
        continue
    print()