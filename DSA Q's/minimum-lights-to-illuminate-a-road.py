class Solution:
    def minLights(self, lights):
        n = len(lights)
        diff = [0] * (n + 1)

        for i, radius in enumerate(lights):
            if radius > 0:
                left = max(0, i - radius)
                right = min(n - 1, i + radius)

                diff[left] += 1
                diff[right + 1] -= 1

        visible = [False] * n
        current = 0

        for i in range(n):
            current += diff[i]
            visible[i] = current > 0

        answer = 0
        i = 0

        while i < n:
            if visible[i]:
                i += 1
                continue

            position = min(i + 1, n - 1)
            answer += 1

            left = max(0, position - 1)
            right = min(n - 1, position + 1)

            for j in range(left, right + 1):
                visible[j] = True

            i += 1

        return answer
