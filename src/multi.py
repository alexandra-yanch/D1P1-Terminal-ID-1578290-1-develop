import sys
print("Какие из этих команд - функции Python?\n1) print\n2) cd\n3) input\n4) ls")
a = input().strip()
a = a.replace(" ", "")
k = 0; alf = '1234'; flag = 0
if len(a) % 2 == 0 or a[0] == ',' or a[-1] == ',': print("нет ответа")
else:
    a = a.split(",")
    if len(set(a)) == len(a):
        for i in a:
            if i not in alf:
                print("нет ответа")
                break
            if i in ['1', '3']: k += 1
        if k == len(a): print("верно")
        else: print("неверно")
    else:
        print("нет ответа")