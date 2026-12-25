'''
[3,5,2,1,6,4]
[1, 2, 3, 3, 4, 5]
1, 2, 3,
3, 4, 5

1 3 2 4 3 5


[1, 2, 3, 3, 3, 4, 5]
1, 2, 3, 3
3, 4, 5

1 3 2 4 3 5 3

we need to make the lower half the longer one

let the upper half define the slots:
so we place upper[0] then lower[0]...

fill even indices: with upper half
fill odd indices: lower half - start odd indices at 

'''


class Solution:
    def wiggleSort(self, nums: List[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        sorted_nums = sorted(nums)
        # every element nums[:mid] is >= all elements nums[mid:]
        mid = math.ceil(len(nums) / 2)
        lower_half = sorted_nums[:mid]
        upper_half = sorted_nums[mid:]

        # fill even with LOWER half
        for i in range(len(lower_half)):
            nums[2 * i] = lower_half[i]
        # fill odd with UPPER half
        for i in range(len(upper_half)):
            nums[2*i + 1] = upper_half[i]
            
        
        

        