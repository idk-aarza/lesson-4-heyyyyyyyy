#Python program to print a star pattern based on the no of rows specified by the user
#Get the no. of rows from user
n=int(input("Enter the no. of rows:"))
#Outer loop for each row
for i in range(1, n+1):
    #Inner loop for each column in the row
    for j in range(i):
        #Print star, end with space instead of new line
        print('*', end= '')
        #After each row, print a new line
    print()