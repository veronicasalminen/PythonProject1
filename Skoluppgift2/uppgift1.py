# Diskutera i grupp, övning 1 veckouppgift 2


level1 = 100
level2 = 300
discount = 0

price = input("Välommen, köp något dyrt: ")
price = float(price)
if price >= level2:
    print("Grattis! Du har avancerat till nivå 2 och får 25% rabatt. ")
    discount = discount + 25
elif price > level1:
    print("Grattis! Du har avancerat till nivå 1 och får 10% rabatt. ")
    discount = discount + 10


final_price = price * (100 - discount) / 100

if final_price < 100:
    print("Priset blir ", final_price)
else:
    print("Efter rabatter blir priset....", final_price)