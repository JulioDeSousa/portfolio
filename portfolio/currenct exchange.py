JAPENESE_YEN=151.05#JPY
TURKISH_LIRA=5.68#TRY
USD=1.4
EURO=1.14#EUR
BRAZIIAN_REAL=4.77#BRL
TRANSACTION_FEE_1=0.035
TRANSACTION_FEE_2=0.03
TRANSACTION_FEE_3=0.025
TRANSACTION_FEE_4=0.02
TRANSACTION_FEE_5=0.015
DISCOUNT=0.05
amount_pounds=float(input("Please enter how many pounds will be converted: "))
round(amount_pounds,2)
while amount_pounds <0 or amount_pounds >2500:
    print("This amount is not a vaild input for amount of pounds")
    amount_pounds=float(input("Please re-enter how many pounds will be converted: "))
    round(amount_pounds,2)
currency_exchange=input("Please enter what currency would u like to exchange into YEN,BRL,EURO,USD or TRY").upper()
if currency_exchange == "YEN":
    converted_amount=round(JAPENESE_YEN*amount_pounds,2)
    symbol="¥"
elif currency_exchange == "TRY":
    converted_amount=round(TURKISH_LIRA*amount_pounds,2)
    symbol="₺"
elif currency_exchange == "BRL":
    converted_amount=round(BRAZIIAN_REAL*amount_pounds,2)
    symbol="R$"
elif currency_exchange == "EURO":
    converted_amount=round(EURO*amount_pounds,2)
    symbol="€"
elif currency_exchange == "USD":
    converted_amount=round(USD*amount_pounds,2)
    symbol="$"
if amount_pounds <=300:
    transaction_fee=round(amount_pounds*TRANSACTION_FEE_1,2)
elif amount_pounds >300:
    transaction_fee=round(amount_pounds*TRANSACTION_FEE_2,2)
elif amount_pounds >750:
    transaction_fee=round(amount_pounds*TRANSACTION_FEE_3,2)
elif amount_pounds >1000:
    transaction_fee=round(amount_pounds*TRANSACTION_FEE_4,2)
elif amount_pounds >2000:
    transaction_fee=round(amount_pounds*TRANSACTION_FEE_5,2)
staff_member=input("Are u a staff member YES/NO: ").upper()
total_cost=round(transaction_fee+amount_pounds,2)
if staff_member == "YES":
    discount_amount=round(total_cost*DISCOUNT,2)
    discount=total_cost*DISCOUNT
    discount=round(total_cost-discount,2)
    print("This is the discount as a member of staff: ",round(discount,2))
elif staff_member == "NO":
    discount_amount=0
    discount=0+total_cost
    print("your discount amount is: ",discount)
else:
    discount_amount=0
    discount=0+total_cost
    print("defulting to NO discount")
print(f"""         ===========================================================
         The amount of pounds you will be transfering: £{amount_pounds}
         The amount of currency you will get in exchange: {symbol}{converted_amount}
         The total cost of the transaction will be: £{total_cost}
         The discount ablied is: {discount_amount}
         The discounted total of the transaction fee will be: £{discount}
         ===========================================================
         """)
         















