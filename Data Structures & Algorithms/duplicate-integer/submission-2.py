class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        my_list = dict()
        def murmur_hash(k: int) -> int:
            k *= 0xcc9e2d51
            k = (k << 15) | (k >> 17)
            k *= 0x1b873593
            return k

        for k in nums:
            h = murmur_hash(k)
            if h in my_list:
                return True
            else:
                index = h
                my_list[index] = k
        return False


    

