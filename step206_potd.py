
class Solution:
    def findCircleNum(self, isConnected):
        n = len(isConnected)
        visited = [False] * n
        count = 0

        def dfs(city):
            visited[city] = True

            for neighbor in range(n):
                if isConnected[city][neighbor] == 1 and not visited[neighbor]:
                    dfs(neighbor)

        for city in range(n):
            if not visited[city]:
                count += 1
                dfs(city)

        return count


# Test cases
solution = Solution()

print(solution.findCircleNum([
    [1, 1, 0],
    [1, 1, 0],
    [0, 0, 1]
]))  # 2

print(solution.findCircleNum([
    [1, 0, 0],
    [0, 1, 0],
    [0, 0, 1]
]))  # 3

print(solution.findCircleNum([
    [1, 0, 0, 1],
    [0, 1, 1, 0],
    [0, 1, 1, 0],
    [1, 0, 0, 1]
]))  # 2

print(solution.findCircleNum([[1]]))  # 1

print(solution.findCircleNum([
    [1, 1],
    [1, 1]
]))  # 1
