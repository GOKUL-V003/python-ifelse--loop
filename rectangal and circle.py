ch=input("rect or circ:").lower()
if ch == "rect":
    breath=int(input())
    lenght=int(input())
    print("area=%d"%(breath*lenght))
    print("per=%d"%(2*(breath+lenght)))
elif ch == "circ":
    r=int(input())
    pi=3.14
    print("area=%f"%(pi*r*r))
    print("circumference=%f"%(2*pi*r))
else:
    print("invalid")    