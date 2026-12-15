class Solution:

    def encode(self, strs: List[str]) -> str:
        enc_str = ""
        for s in strs:
            enc_str += str(len(s)) + '#' + s 

        return enc_str

    def decode(self, s: str) -> List[str]:
        res , i = [], 0

        while i!= len(s):
            j = i
            decoded_str = ""
            while s[j] != '#':
                j += 1
            l_str = int(s[i:j])
            decoded_str = s[j+1:j+l_str+1]
            res.append(decoded_str)
            i = j+l_str+1 

        return res