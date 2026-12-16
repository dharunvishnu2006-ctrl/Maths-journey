import heapq

def kClosest(points, k):
    heap = []

    for point in points:
        x, y = point
        distance = x*x + y*y
        heapq.heappush(heap, (distance, point))

    result = []

    for _ in range(k):
        result.append(heapq.heappop(heap)[1])

    return result


# Examples
print(kClosest([[1,3],[-2,2]], 1))
print(kClosest([[3,3],[5,-1],[-2,4]], 2))

# Hand example
print(kClosest([[0,1],[2,2],[-1,-1],[3,0]], 2))

# Edge cases
print(kClosest([[0,0]], 1))
print(kClosest([[1,1],[2,2]], 0))