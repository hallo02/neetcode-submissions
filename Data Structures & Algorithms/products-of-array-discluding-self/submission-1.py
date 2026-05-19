class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        # prefix left
        left = []
        for idx,i in enumerate(nums):
            if idx==0:
                left.append(i)
            else:
                left.append(i*left[idx-1])
        right=[]
        for idx,i in enumerate(reversed(nums)):
            if idx==0:
                right.append(i)
            else:
                right.append(i*right[idx-1])
        right.reverse()
        print(left,right)
        r=[]
        for idx,i in enumerate(nums):
            if idx == 0:
                r.append(right[1])
            elif idx == len(nums)-1:
                r.append(left[-2])
            else:
                r.append( left[idx-1] * right[idx+1] )
        return r
        


        