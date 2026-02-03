# 31 cricket over-------------------------------
# n=int(input())
# w=n//6
# r=n%6
# print(w)
# print(r)
#--------------------------------------------
#32penalty calculator
# late=int(input())
# if late<11:
#     print("penalty 0")
# elif late>=11 and late<=30:
#     print("penalty 50")
# else:
#     print("penalty 100")
#-----------------------------------------------
#33  number generator
# n=int(input())
# for i in range(1,n+1):
#     print(2*i-1)
#-------------------------------------------
# 34 average calculation
# n=int(input())
# sum=0
# for i in range(n):
#     r=float(input())
#     sum+=r
# print(float(sum//n))
#---------------------------------------------
# 35 lock rules
# n=input()
# l=len(n)
# w=int(n)
# sum=0
# while w>0:
#     sum+=w%10
#     w//=10
# if l==4 and sum>15:
#     print("Acess granted")
# else:
#     print("access denied")
#--------------------------------------------
#36-festival eligibility
# n=int(input())
# if n>=3000 and n%10==0:
#     print("yes")
# else:
#     print("no")
#---------------------------------------------
#37 code cheaker
# n=int(input())
# temp=n
# while temp>=10:
#     temp//=10
# w=n%10
# if temp!=0 and w%2==0:
#     print("valid")
# else:
#     print("invalid")
#-----------------------------------------------
#38 seat booking
# s=200
# n=int(input())
# if n>=1 and n<=200:
#     book=200-n
#     if book>0:
#         print("total booked:%d"%n)
#     else:
#         print("housefull")
#----------------------------------------------
#40 token cheacker
# n=int(input())
# if n%4==0 and n%100!=0:
#     print("Entry")
# else:
#     print("no entry")