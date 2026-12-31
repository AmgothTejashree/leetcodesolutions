class Solution:
    def findLatestTime(self, s):
        ans = ""

        for h in range(12):
            for m in range(60):
                t = "%02d:%02d" % (h, m)

                if all(a == '?' or a == b for a, b in zip(s, t)):
                    if t > ans:
                        ans = t

        return ans
