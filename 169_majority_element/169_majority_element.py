'''
Given an array nums of size n, return the majority element.

The majority element is the element that appears more than ⌊n / 2⌋ times. You may assume that the majority element always exists in the array.

 

Example 1:

Input: nums = [3,2,3]
Output: 3
Example 2:

Input: nums = [2,2,1,1,1,2,2]
Output: 2
 
Question-> 
1) +ve Int -> +ve int
2) size of the array -> 5 * 10^ 4
3) num -> len num 


go over the hashmap and find the max elemnt ->n/2
{3: 2, 2:1}
time: O(N) for counting adn O(N) to go over the hashmap

Follow optimization-:
space: O(1)
nums = [2,2,1,1,1,2,2]
                    | 
res = 2
count = 0
'''
from typing import List
class Solution_Moore:
    def find_majority(nums: List[int])->int:
        res, count = 0,0
        for num in nums:
            if count ==0:
                res = num
            if  num == res:
                count +=1
            else:
                count -=1
        return res

'''dry run
nums = [2,2,1,1,1,2,2]
                    |
        res = 2
        count =1 ->
'''

''' 
Given an array nums of length n and an int k. All the elements are non-negative integers and the same elements are adjacent in the array. Find the majority element. The majority element is any element that appears more than|n/k| times. If there's no majority element return -1.
majority -> n/k


Input: nums = [1, 1, 1, 1, 3, 4, 0, 0, 0, 0, 0, 9], k = 3
Output: 0

n = 12, k = 3
n/k-> 4

Moore's solution-> general
n/2 -> k 1 res
n/3-> track 2 res
n/k -> k-1 res -> 3 res

nums = [1, 1, 1, 1, 3, 4, 0, 0, 0, 0, 0, 9]
                                         |
k = 3
k-1-> 2 res can be tracked
rees = {{1:2}, {0:4}}

verify-> 0


'''

