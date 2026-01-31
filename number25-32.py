n=int(input())
# sum=0
# for i in range(1,n+1):
#     sum+=i
# print(sum)
#----------------------------------------------------
#\
# for i in range(0,n+1,2):
#     print(i)
# for i in range (1,n+1,2):
#     print(i)
#-------------------------------------------------------
##\
# count=0
# a=0
# while n>0:
#     count+=1
#     n//=10
# print(count)

#-------------------------------------------------------
# count=0
# sum=0
# for i in range (1,n+1):
#     rem=n%10
#     sum+=rem
#     n//=10
# print(sum)
#------------------------------------------------------
rev=0
while n>0:
    rev=rev*10+(n%10)
    n//=10
print(rev)