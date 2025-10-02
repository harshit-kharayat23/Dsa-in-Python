from math import *
from math import sqrt
n=58735

num=n
cnt=0

while num>0:
    digit=num%10
    cnt=cnt+1
    print(digit)
    num=num//10


#Count number of Digits
print("Number of Digits",cnt)


def countDigits(num):
    return int(log10(num)+1)


digits=countDigits(557893)
print("Number of Digits are :",digits)



def palindrome(num):

    rev=0
    newNum=num
    while newNum>0:
        digit=newNum%10
        rev=rev*10+digit
        newNum=newNum//10
        
    if rev==num:
        return True
    else:
        return False


print("Reversed Digit is :",palindrome(121))

def armstrongNumber(num):
    n=num
    total=0
    while(n>0):
        digit=n%10
        total=total+digit**3
        n=n//10
    if(total==num):
        return True
    else:
        return False

print(armstrongNumber(1534)) 


def printFactors(num):
    list=[]
    for i in range(1,int(sqrt(num))+1):
        if(num%i)==0:
            list.append(i)
            if(i!=num//i):
                list.append(num//i)
    return sorted(list)


print(printFactors(10))

# store freq in dictionary

nums=[1,2,31,1,2,3,4,8,9]
freqMap={}

for i in range(0,len(nums)):
    if nums[i] in freqMap:
        freqMap[nums[i]]+=1
    else:
        freqMap[nums[i]]=1


print(freqMap)

print(freqMap[3])


#another way of declaring map and mostly used is 
n=len(nums)
hash_map={}
for i in range(0,n):
    hash_map[nums[i]]=hash_map.get(nums[i],0)+1


print(hash_map)