'''
Given an integer array nums and an integer val, remove all occurrences of val in nums in-place. The order of the elements may be changed. Then return the number of elements in nums which are not equal to val.

Consider the number of elements in nums which are not equal to val be k, to get accepted, you need to do the following things:

Change the array nums such that the first k elements of nums contain the elements which are not equal to val. The remaining elements of nums are not important as well as the size of nums.
Return k.


Input: nums = [3,2,2,3], val = 3
Output: 2, nums = [2,2,_,_]


 nums = [2,2,_,_]
               i 
            k
time: O(N)-> iterating once 
space: O(1)

'''
from typing import List
class Solution:
    def remove_elements(nums: List[int], val:int)->int:
        k = 0
        for i in range(len(nums)):
            if nums[i] != val:
                nums[k] = nums[i]
                k +=1

        return k 

'''
Dry Run
nums = [3,7,5,6,7,7,8], val = 7 -> output: [3,5,6,8, _, _, _]

nums = [3,5,_,6,7,7,8]
i = 0, 3 -> 1 ,7 -> 2, 5 -> 3, 6
k = 0, 3 -> 1, 7 -> 1,7 -> 2, 6, 
'''
''' 
Leetcode: 26
Find and remove duplicates when the array is sorted

Input: nums = [1,1,2]
Output: 2, nums = [1,2,_]

'''
class Solution:
    def remove_elements_sorted(nums: List[int], val:int)->int:
        k = 1
        if not nums:
            return 0
        for i in range(1,len(nums)):
            if nums[i] != nums[i-1]:
                nums[k] = nums[i]
                k +=1

        return k 

'''
283:'''