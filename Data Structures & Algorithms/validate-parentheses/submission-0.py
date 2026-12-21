class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        hashmap = {'(' :  ')', '{': '}',  '[' :   ']'}
        for item in s:
            if item in hashmap: 
                stack.append(item)
            else:
                if not stack or hashmap[stack.pop()] != item:
                    return False
                

        return len(stack) == 0