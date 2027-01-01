class Solution:
    def findDuplicate(self, nums: List[int]) -> int:
        # 2 pointers, first pointer iterating through list, second pointer checking rest of list to find a match
        # n^2 time complexity
        # originally use a set to check every time you iterate through list
        # no extra space
        # 2 pointers, excluding 0
        slow, fast = 0, 0
        while True:
            slow = nums[slow]
            fast = nums[nums[fast]]
            if slow == fast:
                break
        new_slow = 0
        while True:
            new_slow = nums[new_slow]
            slow = nums[slow]
            if slow == new_slow:
                return slow
            
        