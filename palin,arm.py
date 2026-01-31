n=int(input())
# temp=n
# rev=0
# while temp>0:
#     rev=rev*10+(temp%10)
#     temp//=10
# if rev == n:
#     print("palindrome")
# else:
#     print("not palindrome")
#------------------------------------------
sum=0
while n>0:
    d=n%10
    sum+=(d*d*d)
    n//=10
if sum==n:
    print("armstrong")
else:
    print("not armstrong")