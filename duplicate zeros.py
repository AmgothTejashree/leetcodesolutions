class Solution:
    def duplicateZeros(self, arr):
        n = len(arr)
        temp = []

        for num in arr:
            temp.append(num)
            if num == 0:
                temp.append(0)

        arr[:] = temp[:n]
