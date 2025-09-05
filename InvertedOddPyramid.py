# * * * * * * * * * 
# * * * * * * * 
# * * * * * 
# * * * 
# * 

n = int(input("Enter no. of rows : "))

for i in range(1,n+1):
    for j in range(11-2*i):
        print('*',end=" ")
    print()