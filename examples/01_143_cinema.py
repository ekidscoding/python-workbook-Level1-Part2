# Каса кінотеатру: ціна квитка залежить від віку і дня
age = int(input("Скільки вам років? "))
day = input("Який сьогодні день? ")

if age < 6:
    price = 0
elif age < 14:
    price = 80
else:
    price = 150

if day == "вівторок" and price > 0:
    price = price // 2
    print("У вівторок знижка - пів ціни!")

if price == 0:
    print("Для вас вхід безкоштовний!")
else:
    print("Ваш квиток коштує " + str(price) + " грн")
