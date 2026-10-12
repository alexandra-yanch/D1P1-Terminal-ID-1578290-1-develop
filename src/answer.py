import sys
print("Какая функция Python печатает текст на экран?")
a = sys.stdin.readline()
if a.lower().strip() == 'print' or a.lower().strip() == 'print()':
    print("верно")
elif a.strip() == '':
    print("нет ответа")
else:
    print("неверно")