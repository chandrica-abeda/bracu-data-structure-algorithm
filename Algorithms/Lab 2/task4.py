#Task_4

def merge(a):
    left, right = a[:len(a) // 2], a[len(a) // 2:]

    l, r = 0, 0

    for i in range(len(a)):
        if not (l < len(left) and r < len(right)):
            while l < len(left):
                a[i] = left[l]
                i += 1
                l += 1
            while r < len(right):
                a[i] = right[r]
                i += 1
                r += 1
            break

        if left[l] < right[r]:
            a[i] = left[l]
            l += 1
        else:
            a[i] = right[r]
            r += 1

    return a


def merge_sort(a):
    return a if len(a) <= 1 else merge(merge_sort(a[:(len(a) // 2)]) + merge_sort(a[(len(a) // 2):]))


if __name__ == '__main__':
    with open('input4.txt') as input_file:
        n = int(input_file.readline().strip())
        m = [int(i) for i in input_file.readline().strip().split()]

    m = merge_sort(m)

    with open('output4.txt', 'w') as output:
        for i in m:
            print(i, file=output, end=' ')
        print(file=output)