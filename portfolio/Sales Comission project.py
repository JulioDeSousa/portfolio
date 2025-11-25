sales=int(input("Please enter your number of sales for the month"))


while sales <0 and sales > 50000:
    print("not within range please renter sales")
    sales=int(input("Please enter your number of sales for the month"))

commission=0

if sales <= 1000:
    commission=0
elif sales < 3000:
    commission=0.02
elif sales < 5000:
    commission=0.05
elif sales <= 10000:
    commission=0.07
elif sales > 10000:
    commission=0.1

Total=sales*commission
print(Total)
