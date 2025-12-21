# 242. Valid Anagrem
class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        test_dict = {}
        for char in s:
            if char not in test_dict:
                test_dict[char] = 1
            else:
                test_dict[char] += 1
        for char in t:
            if char not in test_dict:
                return False
            else:
                test_dict[char] -= 1
        for item in test_dict:
            if test_dict[item] != 0:
                return False
        return True
a = Solution()
print(a.isAnagram(s="anagram", t="nagaram"))
