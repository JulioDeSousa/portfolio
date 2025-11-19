pizzaSize=input("What size do you want small,medium or large")

if pizzaSize =="small":
    pizzaPrice=6.99
elif pizzaSize =="medium":
    pizzaPrice=8.99
elif pizzaSize =="large":
    pizzaPrice=11.99

pizzaToppings=int(input("enter how many toppings do you want up to 5"))
toppingPrice=pizzaToppings*1.2

if pizzaToppings == 2:
    toppingDisscount=toppingPrice*0.1
if pizzaToppings == 3 or pizzaToppings == 4:
    toppingDisscount=toppingPrice*0.15
if pizzaToppings == 5:
    toppingDisscount=toppingPrice*0.2
    

toppingPrice=toppingPrice-toppingDisscount
Total=toppingPrice+pizzaPrice
print(Total)

