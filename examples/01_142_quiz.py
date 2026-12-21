# Вікторина: три питання і підсумок
score = 0

answer = int(input("У якому році вийшов Пайтон? "))
if answer == 1991:
    print("Правильно!")
    score = score + 1
else:
    print("Ні, Пайтон вийшов у 1991 році")

answer = input("Як англійською називають помилку в програмі? ")
if answer == "bug" or answer == "Bug":
    print("Правильно!")
    score = score + 1
else:
    print("Ні, це bug - англійською 'жук'")

answer = int(input("Скільки бітів в одному байті? "))
if answer == 8:
    print("Правильно!")
    score = score + 1
else:
    print("Ні, в одному байті 8 бітів")

if score == 3:
    print("Ідеально! 3 з 3")
else:
    print("Правильних відповідей: " + str(score) + " з 3")
