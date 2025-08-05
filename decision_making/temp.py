temp=int(input("enter temperature:"))

if temp<10:
    print("cold")

elif temp>=10 and temp<=20:
    print("cool")

elif temp>=20 and temp<=25:
    print("mild")

elif temp>=25 and temp<=30:
    print("warm")

elif temp>=30 and temp<=35:
    print("hot")

elif temp>35:
    print("scorching")