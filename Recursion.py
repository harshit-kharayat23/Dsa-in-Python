# count=0
# def fun():
#     global count
#     if(count==4):
#         return
#     count+=1
#     print("Harshit") 
#     fun()

# fun()
# fun()

# print number n number of times

x=int(input("Enter the number : "))
n=int(input("Number of times to print :"))
def printFun(x,n):
    if(n==0):
        return
    print(x)
    printFun(x,n-1)

# head recursion : where the work is done first and then the function is called recursively
def printNum(x,n):
    if(x>n):
        return
    
    print(x)
    printNum(x+1,n)




# tail recusrion || Backtracking


def printN(x,n):
    if(x>n):
        return 
    printN(x+1,n)
    print(x)


printN(x,n)    

