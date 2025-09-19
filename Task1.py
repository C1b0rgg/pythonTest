
# Задание 1
print("Задание 1")
print("Введите строку: ")
s = input().strip()
def is_valid(s):
    mp = {')':'(', ']':'[', '}':'{'}
    stack = []
    for ch in s:
        if ch in '([{':
            stack.append(ch)
        else:
            if not stack or stack[-1] != mp.get(ch):
                return False
            stack.pop()
    return not stack
print('true' if is_valid(s) else 'false')




