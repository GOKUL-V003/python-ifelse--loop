# n=int(input())
# fact=1
# for i in range(1,n+1):
#     fact*=i
# print(fact)
# ------------------------------------------
# n=int(input())
# a=0
# b=1
# for i in range(0,n+1):
#     print(a)
#     c=a+b
#     a=b
#     b=c
# -------------------------------------------
# n=int(input())
# for i in range(1,11):
#     print(f"{n}x{i}={n*i}")
#--------------------------------------------
# a=int(input())
# b=int(input())
# ma=max(a,b)
# while True:
#     if ma%a==0 and ma%b==0:
#         print(ma)
#         break
#     ma+=1
#--------------------------------------------
# a=int(input())
# b=int(input())
# while a!=b:
#     if a>b:
#         a=a-b
#     else:
#         b=b-a
# print(a)
#------------------------------------------
# n = int(input())
# temp = n
# s = 0
# for i in range(len(str(n))):
#     s += temp % 10
#     temp //= 10

# if n % s == 0:
#     print("Harshad Number")
# else:
#     print("Not Harshad Number")
#-------------------------------------------
# n = int(input())
# total = 0
# for num in range(2, n + 1):
#     count = 0
#     for i in range(1, num + 1):
#         if num % i == 0:
#             count += 1
#     if count == 2:
#         total += num
# print(total)
#-------------------------------------------
