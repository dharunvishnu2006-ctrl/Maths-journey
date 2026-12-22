| Date | Problem | Pattern | Time | Hints | Key Insight |
|---|---|---|---|---|---|
| 2026-10-08 | Longest Consecutive Sequence (LC 128) | Hash Set / Array | 42 mins | Rung 0 | Only start sequence counting when `num - 1` is not in the set to guarantee O(n). |
| 2026-10-09 | Container With Most Water (LC 11) | Two Pointers (Opposite Ends) | 50 mins | Rung 0 | The shorter side is the bottleneck; keeping it while shrinking width can never increase area. |

| 2026-10-09 | LC 3: Longest Substring Without Repeating Characters | Sliding Window (Two Pointers + Hash Map) | 36 mins | Rung 0 | Verified edge cases first (`""`, `" "`). Beware indexing off-by-ones when fast-forwarding `left`: defaulting unseen keys in `.get()` requires `-1` rather than `0` to avoid incorrectly shifting the left boundary forward on the initial character. |

| 2026-10-12 | Daily Temperatures (LC 739) | Monotonic Stack | 38 mins | Rung 0 | Solved with monotonic decreasing index stack; skipped standalone prediction step before running |

| Date | Problem | Pattern | Time | Rung | What I learned |
| --- | --- | --- | --- | --- | --- |
| 2026-10-13 | LC 875 Koko Eating Bananas | Binary Search on Answer | 48 min | 0 | When total hours decrease monotonically as speed increases, search the bounded answer space $[1, \max(\text{piles})]$. Use $(p + k - 1) // k$ to compute ceiling strictly with integer arithmetic to avoid IEEE 754 float precision drift on large values. Write plan comments *before* writing code so they guide the build rather than document it after. |

| Date | Problem | Pattern | Time | Rung | What I learned |
| --- | --- | --- | --- | --- | --- |
| 2026-10-14 | Remove Nth Node From End of List (LeetCode 19) | Two Pointers (Fixed-Gap / Fast & Slow) + Dummy Sentinel | 34m | 0 | Using a dummy head unified the edge cases when deleting the true head node, and spacing fast $(n+1)$ ahead positions slow exactly on the predecessor node for an $O(1)$-space, single-pass deletion. |

| Date | Problem | Pattern | Time | Rung | What I learned |
| --- | --- | --- | --- | --- | --- |
| 2026-10-16 | Binary Tree Level Order Traversal (LeetCode 102) | BFS / Level-Order Traversal with Queue (`collections.deque`) | 49m | Rung 2 | Freezing `level_size = len(queue)` acts as a bookmark to process one full tier before child pushes bleed into it, while `deque.popleft()` ensures an $O(N)$ runtime instead of the $O(N^2)$ shifting penalty of `list.pop(0)`. |

| Date | Problem | Pattern | Time | Rung | What I learned |
| --- | --- | --- | --- | --- | --- |
| 2026-10-26 | LeetCode 200: Number of Islands | Graph / DFS Flood Fill | 46 mins | Rung 1 | When you find land ('1'), sink the entire connected island to '0' with DFS across the 4 orthogonal directions so it is never double-counted. Diagonals do not connect. |

| Date | Problem | Pattern | Time | Rung | What I learned |
|---|---|---|---|---|---|
| 2026-10-29 | Kth Largest Element in an Array (Step 186 POTD) | Min-Heap of size k | 25 mins | 2 | Maintain a min-heap capped at size k by popping the minimum whenever length exceeds k; at the end, heap[0] holds the kth largest element in O(N log k) time without sorting the whole array. |

| Date | Problem | Pattern | Time | Rung | What I learned |
| --- | --- | --- | --- | --- | --- |
| 2026-10-30 | Jump Game | Greedy | 63 min | 0 | Just keep track of the farthest index you can reach. If i goes past it, you are stuck (return False). Once farthest reaches the last index, return True early. Also, list copies matter in Python loops or pointers will step on each other. |

| Date | Problem | Pattern | Time | Rung | What I learned |
| --- | --- | --- | --- | --- | --- |
| 2026-11-02 | LeetCode 198 · House Robber | Dynamic Programming (Rolling Variables) | 4:22 pm – 5:06 pm (44 min) | 0 | Alternating parity fails because skipping multiple adjacent houses can give a larger sum; decisions must be made step-by-step using max,which only needs O(1) space since values before i-2 are never revisited. |

| Date | Problem | Pattern | Time | Rung | What I learned |
| :--- | :--- | :--- | :--- | :--- | :--- |
| 2026-11-03 | LeetCode 49: Group Anagrams | Hash Map with Canonical Key | 33min | 1 | Words with identical character counts can share a canonical signature key; sorting characters gives an O(N * K log K) key, but counting 26 letter frequencies into a tuple achieves O(N * K). |

| Date | Problem | Pattern | Time | Rung | What I learned |
| --- | --- | --- | --- | --- | --- |
| 2026-11-04 | Container With Most Water | Two Pointers | 28 min | Rung 0 | Moving the taller wall only decreases width while height stays bottlenecked by the shorter wall; always advance the shorter pointer inward to seek a larger area. |

| Date | Problem | Pattern | Time | Rung | What I learned |
| --- | --- | --- | --- | --- | --- |
| 2026-11-12 | Minimum Size Subarray Sum (LC 209) | Sliding Window | 20 min | 0 (no hints) | Variable sliding window stays O(n) despite nested while loop because left only moves forward at most n times total, and relies on positive inputs for monotonic window sums. |

| Date | Problem | Pattern | Time | Rung | What I learned |
| --- | --- | --- | --- | --- | --- |
| 2026-11-13 | Daily Temperatures (LC 739) | Monotonic Stack | 20 min | 0 | Monotonic decreasing stack stays O(n) despite nested while loop because each day index is pushed once and popped at most once when a strictly warmer temperature arrives. |

| Date | Problem | Pattern | Time | Rung | What I learned |
| --- | --- | --- | --- | --- | --- |
| 18-11-2026 | Koko Eating Bananas (LC 875) | Binary Search on Answer | 26 min | 0 | Total hours sum((p + k - 1) // k) is monotonically non-increasing over [1, max(piles)], letting binary search shrink high = mid whenever hours <= h in O(n log m) time and O(1) space. |

| Date | Problem | Pattern | Time | Rung | What I learned |
| --- | --- | --- | --- | --- | --- |
| 2026-11-19 | Remove Nth Node From End of List (LC 19) | Linked List (Two Pointers + Dummy) | 33 min (3:49–4:22 PM) | Rung 0 | Start both pointers at a dummy node before head so removing the head needs no special case, and advance fast by n + 1 steps so slow stops on the predecessor of the target node when fast hits None. |

| Date | Problem | Pattern | Time | Rung | What I learned |
| --- | --- | --- | --- | --- | --- |
| 2026-11-20 | Validate Binary Search Tree (LC 98) | Trees (DFS + Min/Max Bounds) | 21 min | Rung 0 | Pass strict (low, high) ancestor bounds down each recursive call rather than checking only immediate children, so deeper subtree violations (like 3 inside 5's right subtree) are caught; O(n) time, O(h) space. |

| Date | Problem | Pattern | Time | Rung | What I learned |
| --- | --- | --- | --- | --- | --- |
| 2026-11-21 | Number of Islands (LC 200) | Grid DFS / Connected Components | 37 min | 0 | Sinking visited land cells to `"0"` prevents recounting or infinite loops without extra memory, though recursive DFS risks a stack overflow (`RecursionError`) on very large grids. |

| Date | Problem | Pattern | Time | Rung | What I learned |
| --- | --- | --- | --- | --- | --- |
| 2026-11-23 | K Closest Points to Origin (LC 973) | Heap / Top K Elements | 20 min | 0 | Used a size-k max-heap with negative squared distances to keep the closest points in O(n log k) time and O(k) space. Completed bonus approach and tested edge cases, ties and k = len(points). |

| Date | Problem | Pattern | Time | Rung | What I learned |
| --- | --- | --- | --- | --- | --- |
| 24-11-2026 | Jump Game (LC 55) | Greedy | 43 min | 0 (No hints) | Track the farthest reachable index in one pass using O(n) time and O(1) space. |

| Date | Problem | Pattern | Time | Rung | What I learned |
| --- | --- | --- | --- | --- | --- |
| 25-11-2026 | House Robber (LC 198) | Dynamic Programming | 32 min | 0 (No hints) | Choose between robbing or skipping each house using O(n) time and O(1) space. |

| Date | Problem | Pattern | Time | Rung | What I learned |
| --- | --- | --- | --- | --- | --- |
| 26-11-2026 | Group Anagrams (LC 49) | Arrays & Hashing | 36 min | 0 (No hints) | Group anagrams using a hash map and sorted-word keys. O(nk log k) time and O(nk) space. |

| Date | Problem | Pattern | Time | Rung | What I learned |
|---|---|---|---|---|---|
| 2026-11-28 | Container With Most Water (LC 11) | Two Pointers | 29 min | 0 – No hints | Move the shorter wall because the water level is limited by it. Two pointers reduce brute force O(n²) to O(n) time and O(1) space. |

Date	Problem	Pattern	Time	Rung	What I learned
8 Dec 2026	Max Consecutive Ones III	Sliding Window	23 min	0	Use Sliding Window to find the longest valid subarray by expanding the right pointer and shrinking the left when zeros exceed k.

| Date | Problem | Pattern | Time | Rung | What I learned |
|---|---|---|---|---|---|
| 8 Dec 2026 | Asteroid Collision | Stack | 25 min | 1 | Learned that only `→ ←` causes collisions, and a stack with a while loop handles repeated collisions efficiently. |

| Date | Problem | Pattern | Time | Rung | What I learned |
|---|---|---|---|---|---|
| 9 Dec 2026 | Koko Eating Bananas | Binary search | 35 min | 0 | Binary search finds the minimum valid speed; use ceiling division to calculate hours per pile. |

| Date | Problem | Pattern | Time | Rung | What I learned |
|---|---|---|---|---|---|
| 10 Dec 2026 | Remove Nth Node From End | Linked list (two pointers) | 26 min | 0 | Learned dummy nodes and fast/slow pointers for one-pass deletion, including head removal and empty-list edge cases. |

| Date | Problem | Pattern | Time | Rung | What I learned |
|---|---|---|---|---|---|
11 Dec 2026 | Validate BST (LeetCode 98) | Trees (DFS with bounds) | 35 min | 0 | Every node must satisfy its ancestor's min/max bounds, not just its parent's value. Used recursion to validate BSTs and handle duplicates.

| Date | Problem | Pattern | Time | Rung | What I learned |
15-12-2026

Number of Provinces (LC 547)

DFS / Graph Traversal

~25 min

Medium

Each unvisited city starts a new province. Recursive DFS can hit Python's recursion limit for large inputs.

| Date | Problem | Pattern | Time | Rung | What I learned |
|---|---|---|---|---|---|
| 2026-12-16 | K Closest Points to Origin (LeetCode 973) | Heap / Priority Queue | 33 min | 0 | Squared distance avoids square roots. A max-heap of size k gives O(n log k) time and O(k) space. |

| Date | Problem | Pattern | Time | Rung | What I learned |
|---|---|---|---|---|---|
| 2026-12-17 | Boats to Save People (LeetCode 881) | Greedy + Two Pointers | 29 | Rung 1 – Guided | Sort weights; pair the heaviest with the lightest when they fit. `people.sort()` modifies the original list. |

Date | Problem | Pattern | Time | Rung | What I learned
2026-12-18 | Coin Change (322) | Dynamic Programming | 19 min | 0 | DP finds the minimum coins; greedy can miss the optimal answer.


Date

Problem

Pattern

Time

Rung

What I learned

2026-12-18

Longest Consecutive Sequence (LC 128)

Arrays & Hashing

20 min

0

Using a set and checking sequence starts achieves O(n) time without sorting.

| Date | Problem | Pattern | Time | Rung | What I learned |
|---|---|---|---|---|---|
| 2026-12-22 | Container With Most Water | Two Pointers | 30 min | 0 | Moving the shorter wall safely reduces unnecessary pair checks. |