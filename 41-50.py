#----------------------------------------
# v = int(input())
# if v == 1:
#     print(20)
# elif v == 2:
#     print(50)
# elif v == 3:
#     print(100)
# elif v == 4:
#     print(150)
# else:
#     print("INVALID")
#----------------------------------------------
#42 bill
# W = float(input())
# P = float(input())
# total = W * P
# if W > 10:
#     discount = total * 0.05
#     total = total - discount
# print(total)
#-------------------------------------------
#43
# n=input()
# l=len(n)
# if '7' in n and l>=6:
#     print("strong")
# else:
#     print("week")
#-------------------------------------------
#46
# pin="1234"
# i=0
# while(i<3):
#     n=input()
#     if n==pin:
#         print("access granted")
#         break
#     else:
#         print("blocked")
#     i+=1
#------------------------------------------------------
#49
N = int(input())
K = int(input())
steps = 0
covered = 0
while covered < N:
    covered += K
    steps += 1
print(steps)

