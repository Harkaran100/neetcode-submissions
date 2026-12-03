class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        # first thing that comes to mind is going through the list of strs one at a time check if the sorted str is in hashmap if its not make its sorted the key and append the actual word to the value, in cases the sorted exists simply append the word to the sorted matches key, this will give us all groups the time complexity here is of s where s is number of strings x LlogL where L is the longest str we go through when sorting # space is o of u where u is unique sorts + o of s is all strings
        hashMap = {} # sorted -> group
        for string in strs:
            sortedStr = sorted(string)
            if tuple(sortedStr) not in hashMap:
                hashMap[tuple(sortedStr)] = []
            hashMap[tuple(sortedStr)].append(string)
        return list(hashMap.values())