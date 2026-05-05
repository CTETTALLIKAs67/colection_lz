#ф-ция для формирования ряда Фибоначи до определённого числа
def fibonachi(list):
    size = 0
    if N >= 0:
        list.append(0)
    if N >= 1:
        list.append(1)
        size += 1
    while (list [size] + list [size - 1]) < N:
        list.append(list[size] + list [size - 1])
        size += 1
    return size + 1

#изменение списка согласно условию
def transformation (list, size):
    for i in range (0, size):
        if list[i] % 2 == 0:
           list[i] *= 2
        else:
           list[i] = fib[i] ** 2
    return list

#ищем минимальный и максимальный элемент в списке
def poisk_min_max (list, size, min, max):
    for i in range (0, size):
        if list[i] < min:
            min = list[i]
        elif list[i] > max:
            max = list[i]
    return min, max

fib = []
N = int(input("Введите чило, до которого хотите сформировать ряд Фибоначи "))

size = fibonachi(fib)
print ("Ваш ряд будет выглядеть так: ", fib, "Колличество элементов в ряду равно", size)

new_fib = transformation (fib, size)
print ("После преобразований, что описаны в условии, а именно каждый чётный элемент умножить на 2, а нечётный возмести в квадрат, ряд будет выглядеть следующим образом:", new_fib)

min = 0
max = 0
min, max = poisk_min_max(fib, size, min, max)
print ("Минимальным элементом в этом списке будет", min, "Максимальным элементом - ", max)