n=int(input())
count=0
# for i in range(1,n+1):
#     if n%i==0:
#         count+=1
# if count==2:
#     print("prme")
# else:
#     print("not prime")
#-------------------------------------------------
# for i in range(1,n+1):
#     if n%i==0:
#         print(i,end="")
#-------------------------------------------------
# for num in range(2, n + 1):
#     count = 0
#     for i in range(1, num + 1):
#         if num % i == 0:
#             count += 1
#     if count == 2:
#         print(num)
#-------------------------------------------------
for i in range(1,n):
    if n%i==0:
        print(i)