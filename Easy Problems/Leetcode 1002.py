class Solution:
    def commonChars(self, words: list[str]) -> list[str]:
        freq = Counter(words[0])
        for word in words:
            cnt = Counter(word)
            for ch in freq:
                freq[ch] = min(freq[ch],cnt[ch])
        
        res = []
        for ch in freq:
            for i in range(freq[ch]):
                res.append(ch)
        
        return res