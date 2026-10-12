import sys
print("Что напечатает print(2 + 3)?\n1) 23\n2) 5\n3) 2 + 3\n4) ошибка")
a = sys.stdin.readline()
if a.strip() == '2':
    print("верно")
elif a.strip() in ['1', '3', '4']:
    print("неверно")
else:
    print("нет ответа")