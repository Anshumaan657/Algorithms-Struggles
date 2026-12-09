class Solution:
    def matchReplacement(self, s, sub, mappings):
        can = [[False] * 128 for _ in range(128)]

        for i in range(128):
            can[i][i] = True

        for old, new in mappings:
            can[ord(old)][ord(new)] = True

        for middle in range(128):
            for start in range(128):
                for end in range(128):
                    can[start][end] = (
                        can[start][end] or
                        (can[start][middle] and can[middle][end])
                    )

        length = len(sub)

        for start in range(len(s) - length + 1):
            possible = True

            for j in range(length):
                if not can[ord(sub[j])][ord(s[start + j])]:
                    possible = False
                    break

            if possible:
                return True

        return False
