newPhone=int(input("Enter price of new phone"))

while newPhone <0 or newPhone > 1000:
    print("not vaild")
    newPhone=float(input("Enter price of new phone"))

condition=input("Enter condition of phone being Excellent,Good,OK or Poor")

resale=0

if condition == "Excellent":
        resale=newPhone*0.7
elif condition == "Good":
        resale=newPhone*0.55
elif condition == "OK":
        resale=newPhone*0.4
elif condition == "Poor":
        resale=newPhone*0.2
print(resale)
