class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        my_list = dict()
        def murmur_hash(k: int) -> int:
            k *= 0xcc9e2d51
            k = (k << 15) | (k >> 17)
            k *= 0x1b873593
            return k
        for k in nums:
            if murmur_hash(k) in my_list:
                return True
            else:
                index = murmur_hash(k)
                my_list[index] = k
        return False


    

