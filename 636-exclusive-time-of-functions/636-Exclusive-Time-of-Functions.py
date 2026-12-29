class Solution:
    def exclusiveTime(self, n: int, logs: list[str]) -> list[int]:
        stack = []
        result = [0] * n
        prev_time = 0

        for log in logs:
            parts = log.split(":")

            function_id = int(parts[0])
            event = parts[1]
            timestamp = int(parts[2])

            if event == "start":
                if stack:
                    result[stack[-1]] += timestamp - prev_time

                stack.append(function_id)
                prev_time = timestamp

            else:
                result[stack.pop()] += timestamp - prev_time + 1
                prev_time = timestamp + 1

        return result
        