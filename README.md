# DSA Code Practice

Curated algorithmic problem solutions, mathematical intuitions, and implementations structured by pattern.

---

## Structure

### `0-deep-root/` — Foundations
- Binary Trees (traversals, path sums, tree construction, height, balance)
- Recursion fundamentals & subsets
- GCD, power functions, binary search basics

### `1a-arrays/` — Arrays & Prefix Sums
- In-place reversal, rotation (modular arithmetic), negation marking
- Prefix sums, zero-sum subarrays, pivot index

### `1b-sorting/` — Sorting & Inversion Elimination
- Insertion sort, Selection sort, Merge sort, Quick sort (Lomuto partition)
- Inversion counting (Reverse Pairs — LC 493)
- Dutch National Flag / 3-way partition (Sort Colors — LC 75)
- Interval scheduling & merging (Merge Intervals — LC 56)
- Sorting-as-preprocessing (Minimum Absolute Difference — LC 1200)

### `1c-hashing/` — Hashing & Modular Arithmetic
- Complement lookup (Two Sum — LC 1)
- Frequency counting (Valid Anagram — LC 242)
- Canonical key grouping (Group Anagrams — LC 49)
- Top K elements (Top K Frequent — LC 347)
- Chain reaction & memoization (Longest Consecutive — LC 128)
- Prefix sum + hash map (Subarray Sum = K — LC 560)
- Constraint tracking (Valid Sudoku — LC 36)
- Meet in the middle (4Sum II — LC 454)
- Subarray divisibility (Continuous Subarray Sum — LC 523)

### `2a-two-pointers/` — Two Pointers
- Opposite-end pointers on sorted arrays (Two Sum II — LC 167)
- Bottleneck scout principle (Trapping Rain Water — LC 42)
- Greedy boundary elimination (Container With Most Water — LC 11)
- U-shape convergence (Squares of Sorted Array — LC 977)
- Triplet sum reduction & deduplication (3Sum — LC 15)
- Reader/Writer partition, deduplication & compression (Remove Duplicates I & II — LC 26, LC 80; String Compression — LC 443)

### `2b-sliding-window/` — Sliding Window
- Fixed-size window sum (Max Sum Subarray of Size K)
- Index-jump uniqueness window (Longest Substring Without Repeating Characters — LC 3)
- Frequency-constrained minimum window (Minimum Window Substring — LC 76)
- Fixed-size permutation matching (Permutation in String — LC 567)
- Budget-constrained `max_freq` window (Longest Repeating Character Replacement — LC 424)
- At-most-K distinct elements (Fruit Into Baskets — LC 904)
- Variable-size minimize sum (Minimum Size Subarray Sum — LC 209)
- Exact-K counting via `atMost(K) - atMost(K - 1)` (Subarrays with K Different Integers — LC 992)

### `2c-binary-search/` — Binary Search & Monotonic Predicates
- Classic binary search & monotonic predicate framing (Binary Search — LC 704)
- First/last occurrence templates (Find First and Last Position — LC 34)
- Structural search in rotated arrays (Search in Rotated Sorted Array — LC 33; Find Minimum — LC 153)
- Local-slope peak finding (Find Peak Element — LC 162)
- Answer-space minimization (Koko Eating Bananas — LC 875; Capacity to Ship Packages — LC 1011; Minimum Days to Make m Bouquets — LC 1482)
- Answer-space maximization (Aggressive Cows / Magnetic Force — SPOJ / LC 2517)

### `2d-stack-and-monotonic-stack/` — Stacks, Monotonic Stacks & Deques
- Stack delimiter matching (Valid Parentheses — LC 20)
- Next greater element (Daily Temperatures — LC 739)
- Previous greater element & span absorption (Online Stock Span — LC 901)
- Dual-boundary histogram area via NSE + PSE (Largest Rectangle in Histogram — LC 84)
- Greedy monotonic removal (Remove K Digits — LC 402)
- Contribution counting via PSE/NSE (Sum of Subarray Minimums — LC 907)
- Monotonic deque (Sliding Window Maximum — LC 239)
- Lazy two-stack FIFO queue (Implement Queue using Stacks — LC 232)

### `3a-recursion-review/` — Recursion & Backtracking
- Branching recursion & memoization (Climbing Stairs — LC 70)
- Constrained decision trees (Generate Parentheses — LC 22; Letter Combinations of a Phone Number — LC 17)
- Include/exclude subsets & combinations (Subsets — LC 78; Combinations — LC 77; Subsets II — LC 90)
- Permutation & sum backtracking with duplicate pruning (Permutations I & II — LC 46, LC 47; Combination Sum I & II — LC 39, LC 40)
- Constraint-heavy pruning (N-Queens — LC 51)

### `3b-trees/` — Binary Trees & BSTs
- Tree node utilities, level-order builders & foundational DFS/BFS drills
- Level-order BFS & directional DFS (Right Side View — LC 199; Zigzag Level Order — LC 103)
- Bottom-up invariants & path sums (Lowest Common Ancestor — LC 236; Binary Tree Maximum Path Sum — LC 124)
- BST validation & ordered traversal (Validate BST — LC 98; Kth Smallest in BST — LC 230)
- Structural reconstruction & serialization (Construct from Preorder & Inorder — LC 105; Serialize & Deserialize — LC 297; Flatten to Linked List — LC 114)
- Branching prefix sums & state-pair Tree DP (Path Sum III — LC 437; House Robber III — LC 337)

### `3c-graphs/` — Graphs (BFS & DFS)
- Implicit grid connected components & area (Number of Islands — LC 200; Max Area of Island — LC 695)
- Explicit adjacency matrix components (Number of Provinces — LC 547)
- Multi-source BFS wavefront timing (Rotting Oranges — LC 994)
- Edge-list adjacency construction & undirected cycle detection (Graph Valid Tree — LC 261; Cycle Detection)
- Object/pointer graph cloning with stateful map (Clone Graph — LC 133)
- Bipartite 2-coloring & odd-cycle detection (Is Graph Bipartite? — LC 785)
- Reverse-edge multi-source boundary BFS (Pacific Atlantic Water Flow — LC 417)

### `4b-topological-sort/` — Directed Graphs & Topological Sort
- Kahn's algorithm / in-degree BFS cycle detection (Course Schedule — LC 207)

---

## Usage

All solutions are written in standalone Python with test cases or assertions included:

```bash
python3 1c-hashing/two_sum.py
python3 2a-two-pointers/water_trap.py
python3 3c-graphs/twin_coast_ridge.py
python3 4b-topological-sort/graduation_bottleneck.py
```
