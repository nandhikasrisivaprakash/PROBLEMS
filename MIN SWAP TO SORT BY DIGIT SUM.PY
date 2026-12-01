class Solution:
    def minSwaps(self, nums: list[int]) -> int:
        def get_digit_sum(num: int) -> int:
            total = 0
            while num > 0:
                total += num % 10
                num //= 10
            return total

        n = len(nums)
        # Pair each element with its digit sum and original index
        indexed_nums = [(get_digit_sum(num), num, i) for i, num in enumerate(nums)]
        
        # Sort by digit sum, then by the number's value
        indexed_nums.sort()
        
        visited = [False] * n
        swaps = 0
        
        for i in range(n):
            # Skip if already visited or already in the correct position
            if visited[i] or indexed_nums[i][2] == i:
                continue
            
            cycle_size = 0
            curr = i
            while not visited[curr]:
                visited[curr] = True
                # Move to the original index of the element that belongs at 'curr'
                curr = indexed_nums[curr][2]
                cycle_size += 1
                
            if cycle_size > 1:
                swaps += cycle_size - 1
                
        return swaps
