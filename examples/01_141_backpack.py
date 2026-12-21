# Збираємо рюкзак: що покласти, залежить від дня
lessons = int(input("Скільки сьогодні уроків? "))
has_pe = input("Чи є фізкультура? (так/ні) ")
weather = input("Яка погода? (сонце/дощ/сніг) ")

items = 3
print("Кладемо підручники, зошити і пенал")

if has_pe == "так":
    items = items + 1
    print("Кладемо спортивну форму")

if lessons >= 6:
    items = items + 1
    print("Кладемо обід")

if weather == "дощ" or weather == "сніг":
    items = items + 1
    print("Кладемо змінне взуття")

print("Речей у рюкзаку: " + str(items))
