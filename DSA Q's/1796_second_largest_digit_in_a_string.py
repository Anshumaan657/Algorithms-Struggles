class Solution:
    def secondHighest(self, s: str) -> int:
        largest = second = -1

        for ch in s:
            if ch.isdigit():
                num = int(ch)

                if num > largest:
                    second = largest
                    largest = num

                elif largest > num > second:
                    second = num

        return second