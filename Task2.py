# Задание 2
print("Задание 2")
import ast
def merge(nums1, m, nums2, n):
    i, j, k = m-1, n-1, m+n-1
    while j >= 0:
        if i >= 0 and nums1[i] > nums2[j]:
            nums1[k] = nums1[i]
            i -= 1
        else:
            nums1[k] = nums2[j]
            j -= 1
        k -= 1

if __name__ == "__main__":
    print("Введите первый массив: ")
    nums1 = ast.literal_eval(input().strip())
    print("Введите m: ")
    m = int(input().strip())
    print("Введите второй массив: ")
    nums2 = ast.literal_eval(input().strip())
    print("Введите n: ")
    n = int(input().strip())
    merge(nums1, m, nums2, n)
    print("Результат объединения: ")
    print(nums1)
