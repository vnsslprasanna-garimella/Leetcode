class Solution: # One-liner | 0 ms | Beats 100% | O(n)/O(n)
    def replaceDigits(self, s: str) -> str:
        return ''.join(chr(ord(s[i-1]) + int(c)) if i % 2 else c for i, c in enumerate(s))