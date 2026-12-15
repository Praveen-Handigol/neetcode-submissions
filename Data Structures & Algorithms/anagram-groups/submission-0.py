class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        anagram_map = {}

        for i in strs:
            sorted_str = "".join(sorted(i))

            if sorted_str not in anagram_map:
                anagram_map[sorted_str] = [i]
                # anagram_map[sorted_str].append(i)
            else:
                anagram_map[sorted_str].append(i)

        return list(anagram_map.values())