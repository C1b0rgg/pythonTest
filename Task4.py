#Задание 4
print("Введите s: ")
s = input().strip()
print("Введите t: ")
t = input().strip()
print("Результат: ")
if len(s) != len(t):
    print('false')
else:
    cnt = [0]*26
    for a, b in zip(s, t):
        cnt[ord(a)-97] += 1
        cnt[ord(b)-97] -= 1
    print('true' if all(x == 0 for x in cnt) else 'false')
