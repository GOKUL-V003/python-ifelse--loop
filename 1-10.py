#1BALANCE SCORE
# n=input()
# l=len(n)
# h=l//2
# sum1=0
# sum2=0
# for i in range(h):
#     sum1+=int(n[i])
# for i in range(h,l):
#     sum2+=int(n[i])
# if sum1==sum2:
#     print("balanced")
# else:
#     print("not balanced")
#------------------------------------------------------
#2 ATM
# bal=int(input())
# wit=int(input())
# r=bal-wit
# if wit%100==0 and  wit<=bal and r>=500:
#     print("sucess")
# else:
#     print("rejected")
#3 SECURITY CODE
# n=int(input())
# sum=0
# while n!=0:
#     d=n%10
#     sum+=d
#     n//=10
# if sum%3==0 and (n%10)%2==0:
#     print("VALID")
# else:
#     print("INVALID")
#------------------------------------------------------
#4 price
# price=200
# age=int(input())
# if age<5:
#     print("0")
# elif age>=5 and age<=12:
#     print(price//2)
# elif age>12 and age<=59:
#     print(price)
# elif age>=60:
#     print(price*.3)
#---------------------------------------------------
#4 digit checker
# n=int(input())
# count=0
# add=0
# while n>0:
#     a=n%10
#     if a%2==0:
#         count+=1
#     else:
#         add+=1
#     n//=10
# print(count)
# print(add)
#--------------------------------------------------
#6 bank loan
# cgpa=float(input())
# add=int(input())
# arr=int(input())
# if cgpa>=7  and add>=75 and arr==0:
#     print("eligible")
# else:
#     print("not eligble")
#---------------------------------------------------
# #7smart number
# n=int(input())
# sum=0
# add=0
# while n>0:
#     a=n%10
#     sum=0
#     for i in range(1,a+1):
#         if a%i==0:
#             sum+=1
#     if sum==2:
#         add+=a
#     n//=10
# print(add)
#---------------------------------------------
# 8 min numvber
# n= int(input())
# mi=int(input())
# for i in range(1,n+1):
#     t= int(input())
#     if t<mi:
#         mi=t
# print(t)
#----------------------------------------------
#9 employee id
# n=input()
# l=len(n)
# if int(n)%7==0 and int(l)==6:
#     print("valid")
# else:
#     print("not valid")
#-----------------------------------------------------
#10 palindrome
# n = int(input())
# temp = n
# rev = 0
# while temp > 0:
#     rev = rev * 10 + (temp % 10)
#     temp //= 10
# if rev == n:
#     print("Mirror")
# else:
#     print("Not Mirror")
