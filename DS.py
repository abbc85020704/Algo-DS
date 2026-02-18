def bubble_sort(my_list):
    n = len(my_list)
    for i in range(n):
        for j in range(0, n - 1):
            if my_list[j] > my_list[j+1]:
                temp = my_list[j]
                my_list[j] = my_list[j+1]
                my_list[j+1] = temp
    return my_list


print(bubble_sort([4, 3, 1, 2, 6, 5, 8, 7]))


def selection_sort(my_list):   # 從未排序數字中找出最小值, 並放到未排序數字的最左邊, 標示成已排序
    n = len(my_list)
    for i in range(n):
        min_index = i
        for j in range(i, n):
            if my_list[min_index] > my_list[j]:
                min_index = j
        temp = my_list[i]
        my_list[i] = my_list[min_index]
        my_list[min_index] = temp
    return my_list


print(selection_sort([4, 3, 1, 2, 6, 5, 8, 7]))
