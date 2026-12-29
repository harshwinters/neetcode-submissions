class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        if s == "":
            return 0
        build = s[0]
        longest = 0
        start = 0
        slider = 1
        while slider < len(s):
            if s[slider] not in build:
                build += s[slider]
            else:
                longest = max(longest, len(build))
                build += s[slider]
                build = build[build.index(s[slider]) + 1:]
            slider += 1
        longest = max(longest, len(build))
        return longest