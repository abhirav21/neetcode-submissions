class Solution:
    def findClosestElements(self, arr: List[int], k: int, x: int) -> List[int]:
        l, r = 0, len(arr) - 1

        while r - l + 1 > k:
            if abs(arr[l] - x) > abs(arr[r] - x):
                l += 1                # left end is farther: drop it
            else:
                r -= 1                # right end is farther, or a tie: drop it
        return arr[l : r + 1]