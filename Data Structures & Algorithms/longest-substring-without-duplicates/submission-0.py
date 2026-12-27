class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        left = 0
        right = 0
        max_count = 0
        count = 0
        hashmap = {}
        
        while right < len(s):
            if s[right] not in hashmap:
                hashmap[s[right]] = 0
                count += 1
                right += 1
                
                if count > max_count:
                    max_count = count
            else:
                del hashmap[s[left]]
                left += 1
                count -= 1
                
        return max_count
