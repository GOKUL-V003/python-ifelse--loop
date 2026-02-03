#11 digit rotation -----------------------------------
# n=int(input())
# temp=n
# rev=0
# while temp>0:
#     rev=rev*10+(temp%10)
#     temp//=10
# su=n+rev
# print(su)
#--------------------------------------------------
#12 notes
# amt = int(input())
# if amt % 100 != 0:
#     print("Invalid Amount")
# else:
#     notes = [ 500, 200, 100,50,20,10,1]
#     for n in notes:
#         count = amt // n
#         if count > 0:
#             print(n, ":", count)
#             amt = amt % n
#-----------------------------------------------
#13 strong id
# n = int(input())
# temp = n
# total = 0
# while temp > 0:
#     d = temp % 10
#     fact = 1
#     for i in range(1, d + 1):
#         fact *= i
#     total += fact
#     temp //= 10
# if total == n:
#     print("Strong ID")
# else:
#     print("Not Strong ID")
#------------------------------------------------
#15discout
# n=int(input())
# if n<1000:
#     print(n)
# elif n>=1000 and n<3000:
#     print(n+(n*.1))
# elif n>=3000 and n<5000:
#     print(n+(n*.2))
# elif n>=5000:
#     print(n+(n*.3))
#----------------------------------------------
#16 valid number
# n=int(input())
# add=0
# c=0
# temp=n
# while n>0:
#     w=n%10
#     add+=w
#     n//=10
# while temp>0:
#     h=temp%10
#     c*=h
#     temp//=10
# if add%2==0 and c%3==0:
#     print("valid")
# else:
#     print("not valid")
#-------------------------------------------
# n = int(input())
# count = 0

# for i in range(1, n+1):
#     temp = i
#     has_four = False

#     while temp > 0:
#         if temp % 10 == 4:
#             has_four = True
#             break
#         temp //= 10
#     if not has_four:
#         count += 1
# print(count)
#---------------------------------------
#18 digit lock pattern
# n=int(input())
# temp=n
# zero=False
# while temp>0:
#     if temp%10==0:
#         zero=True
#         break
#     temp//=10
# if zero==True and n%10==5:
#     print("valid")
# else:
#     print("invalid")
#---------------------------------------------
#19 reverse till prime
# n = int(input())


# rev = 0
# temp = n
# while temp > 0:
#     rev = rev * 10 + temp % 10
#     temp //= 10
# if rev <= 1:
#     print("Not Prime")
# else:
#     is_prime = True
#     for i in range(2, rev):
#         if rev % i == 0:
#             is_prime = False
#             break
#     if is_prime:
#         print("Prime")
#     else:
#         print("Not Prime")
#----------------------------------------------------
