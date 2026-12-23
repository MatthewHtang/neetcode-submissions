class Solution:
    def isValid(self, s: str) -> bool:
        # Store unmatched opening bracket
        stack = []

        # Map the those closing brackets with their openings
        closeToOpen = {
            ")" : "(",   #) -> return (
            "]" : "[",   #] -> return [
            "}" : "{"   #} -> return {
        }

        for c in s:
            if c in closeToOpen:
                if stack and stack[-1] == closeToOpen[c]:
                    stack.pop()
                else:
                    return False

            else:
                stack.append(c)
        return True if not stack else False