class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        s_mod = "".join(sorted(s))
        t_mod = "".join(sorted(t))
        
        if len(s_mod)!= len(t_mod):
            return False
        
        for i in range(0,len(s_mod)):
            if s_mod[i] != t_mod[i]:
                return False

        return True