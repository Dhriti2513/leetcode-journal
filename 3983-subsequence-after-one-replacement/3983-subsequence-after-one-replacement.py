class Solution:
    def canMakeSubsequence(self, s: str, t: str) -> bool:
        n, m = len(s), len(t)
        if n > m:
            return False
            
        pref = [-1] * n
        j = 0
        for i in range(n):
            while j < m and t[j] != s[i]:
                j += 1
            if j < m:
                pref[i] = j
                j += 1
            else:
                break
                
        if pref[n - 1] != -1:
            return True
            
        suff = [-1] * n
        j = m - 1
        for i in range(n - 1, -1, -1):
            while j >= 0 and t[j] != s[i]:
                j -= 1
            if j >= 0:
                suff[i] = j
                j -= 1
            else:
                break
                
        for i in range(n):
            left = pref[i - 1] if i > 0 else -1
            right = suff[i + 1] if i + 1 < n else m
            if (i == 0 or left != -1) and (i == n - 1 or right != -1):
                if right - left > 1:
                    return True
                    
        return False