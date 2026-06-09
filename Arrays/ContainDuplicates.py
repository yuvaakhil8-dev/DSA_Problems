def contains_duplicates(nums):
    seen = set()
    
    for num in nums:
        if num in seen:
            return True
        seen.add(num)
        
    return False

print(contains_duplicates([1,2,3,3]))