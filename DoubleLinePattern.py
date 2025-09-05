# * * 
# * * 
# * 
# * * 
# * *
#  
n = int(input("Enter no. of rows : "))

for i in range(0,n):
    for j in range(0,2):
        if(i == 2 and j == 1):
            continue
        print('*',end=" ")
    print()