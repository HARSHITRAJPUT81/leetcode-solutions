class Solution:
    def toggleLightBulbs(self, bulbs):
        arr = [False] * 101

        for bulb in bulbs:
            arr[bulb] = not arr[bulb]

        return [i for i in range(1, 101) if arr[i]]