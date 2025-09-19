#Задание 3
print("Задание 3")
import ast
def max_profit(prices):
    min_price = 10**9
    profit = 0
    for p in prices:
        if p < min_price:
            min_price = p
        elif p - min_price > profit:
            profit = p - min_price
    return profit

if __name__ == "__main__":
    print("Введите массив цен: ")
    prices = ast.literal_eval(input().strip())
    print("Максимальная прибыль: ")
    print(max_profit(prices))
