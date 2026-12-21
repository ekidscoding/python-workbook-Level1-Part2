# Піца для друзів: скільки шматочків дістанеться кожному
pizzas = int(input("Скільки піц замовили? "))
people = int(input("Скільки людей за столом? "))

slices = pizzas * 8
print("Усього шматочків: " + str(slices))
print("Кожному: " + str(slices // people))
print("Залишиться: " + str(slices % people))
