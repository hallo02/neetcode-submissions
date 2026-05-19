class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        visited={}
        idx=0
        while idx < len(nums):
            print(f"round {idx}")
            print(f"check for {target-nums[idx]} in visited")
            if target-nums[idx] in visited:
                print("found")
                a=idx
                b=visited[target-nums[idx]]
                return sorted([a,b])
            else:
                visited[nums[idx]]=idx
                print(visited)
                idx += 1
        return []