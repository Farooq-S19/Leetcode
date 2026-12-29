class Solution:
    def merge(self, intervals: list[list[int]]) -> list[list[int]]:
        pair = []
        intervals.sort()

        for interval in intervals:
            if pair and pair[-1][1] >= interval[0]:
                pair[-1][1] = max(pair[-1][1], interval[1])
            else:
                pair.append(interval[:])

        return pair