# patterns
'''
1 2 3 4 5
  2 3 4 5
    3 4 5
      4 5
        5
'''
n= int(input("enter the number of rows:"))
for i in range (n):
    for j in range (n-i):
        print(" ", end ="")
    for k in range (i+1):
        print("*")
        print("")
