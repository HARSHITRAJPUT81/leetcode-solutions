class Solution:
    def findSubsequences(self, nums):
        res = []
        path = []

        def backtrack(start):
            if len(path) >= 2:
                res.append(path[:])

            used = set()

            for i in range(start, len(nums)):

                # Skip duplicates at the same recursion level
                if nums[i] in used:
                    continue

                # Check non-decreasing condition
                if path and nums[i] < path[-1]:
                    continue

                used.add(nums[i])
                path.append(nums[i])

                backtrack(i + 1)

                path.pop()

        backtrack(0)

        return res