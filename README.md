# Sorting Algorithms Study

🇧🇷 **[Versão em português](README.pt-BR.md)**

**📖 [Beginner-friendly guide](#-beginner-friendly-guide)** (just below, click each algorithm to expand) · [as a separate page](ALGORITHMS.md)

A project **for studying and comparing** sorting algorithms in Python.
Six algorithms sort the **same random list at the same time**, side by side,
and you can slow them down to follow every step.

Below each chart you can see the **Python code that is running**, with the
current line highlighted, so you can connect what happens to the bars with
what happens in the code.

> The visualizer's on-screen labels and the code's variable names are in Portuguese
> (e.g. *Passos* = steps, *Comparações* = comparisons, *Trocas/escritas* = swaps/writes,
> *Pilha* = call stack, *PRONTO!* = done).

## Algorithms

| Algorithm | Idea | Complexity (average) |
|---|---|---|
| **Bubble Sort** | Compares neighbours and swaps them; the largest "bubbles up" to the end | O(n²) |
| **Insertion Sort** | Takes the next element and pushes it left until it reaches its place | O(n²) |
| **Selection Sort** | Finds the smallest of the rest and puts it in the next position | O(n²) |
| **Merge Sort** | Splits in half until single elements remain, then merges the halves | O(n log n) |
| **Quick Sort** | Picks a pivot: smaller to the left, bigger to the right, and repeats | O(n log n) |
| **Heap Sort** | Builds a heap (largest on top) and removes the top repeatedly | O(n log n) |

## How to run

```bash
pip install -r requirements.txt
python sorting_visualizer.py
```

The program starts **paused**. Press **SPACE** to start all of them together.

## Controls

| Key | Action |
|---|---|
| SPACE | pause / resume |
| ↑ / ↓ | faster / slower |
| → (while paused) | advance one step at a time |
| F | toggle between bars and circles |
| R | new random list |
| + / - | more / fewer elements |
| ESC | quit |

## Reading the screen

- 🟡 **Yellow:** elements being compared
- 🔴 **Red:** element being swapped or written
- 🟢 **Green:** element already in its final position
- **Light band behind the bars:** the part of the list the algorithm is working on
- **Yellow line in the code (`>`):** the line about to run
- **Blue lines in the code:** calls waiting for another one to finish (call stack / recursion)
- **Counters:** steps, comparisons, swaps/writes and call stack depth

Each **step** is one operation (a comparison, a swap/write or a split), and all
algorithms move at the same pace. Whoever finishes first did the least work.

## How it works under the hood

- **Each algorithm is a generator:** instead of sorting everything at once, it performs
  one operation and uses `yield` to hand control back to the screen, which draws the current state.
- **The code on screen is the real code:** it is read from the file itself with the
  `inspect` module, and the highlighted line comes from where the generator is paused
  (`gi_frame.f_lineno`). If you change an algorithm, the screen shows your version.
- The `estado[...]` lines (counters) and `yield {...}` lines (what to paint on the bars)
  exist only for the visualization and are hidden on screen.

## Practice ideas

- Implement another algorithm in the same style (Shell Sort, Counting Sort, Cocktail Sort…)
  and add it to the `ALGORITMOS` list.
- Try already sorted or reversed lists and see how each algorithm reacts.
- Change Quick Sort's pivot choice and compare.

---

## 📖 Beginner-friendly guide

Click each item to expand it: how it works, a step-by-step run on the list `[5, 2, 4, 1, 3]`, what to watch in the visualizer and when to use it.

<details>
<summary><b>Before we start: a few terms</b> — basic concepts (O(n²), stability, recursion…)</summary>

- **Complexity O(...)**: a way of describing how the amount of work grows as the list grows.
  - **O(n²)**: doubling the list size ≈ **4×** the work. With 1,000 items, ~1,000,000 operations.
  - **O(n log n)**: doubling the list size ≈ a bit more than **2×** the work. With 1,000 items, ~10,000 operations.
- **Best case / worst case**: some algorithms are fast when the list is already almost sorted, and slow in other situations.
- **Stable**: if two elements are equal, they keep the relative order they had before sorting.
  This matters when you sort records with more than one field (e.g. sorting students by grade while keeping alphabetical order among those who tied).
- **In-place**: sorts inside the list itself, without needing a copy of the same size.
- **Recursion**: a function that calls itself to solve a smaller piece of the problem.
  In the visualizer, this shows up in the **stack counter** and in the **blue lines** of the code panel.

</details>

<details>
<summary><b>1. Bubble Sort</b> — swaps neighbours until there is nothing left to swap</summary>

### The idea
Walk through the list comparing **neighbours** and swap them if they are out of order.
After each full pass, the **largest element "bubbles up"** to the end, like a bubble rising in water.

**Analogy:** a line of people ordered by height where each person can only look at the one next to them and swap places with them.

### Step by step with `[5, 2, 4, 1, 3]`

**Pass 1** (carries the 5 to the end):
```
[5, 2, 4, 1, 3]   5 > 2? yes, swap
[2, 5, 4, 1, 3]   5 > 4? yes, swap
[2, 4, 5, 1, 3]   5 > 1? yes, swap
[2, 4, 1, 5, 3]   5 > 3? yes, swap
[2, 4, 1, 3, 5]   ✔ the 5 is in its final place
```
**Pass 2** (carries the 4 to the second-to-last position):
```
[2, 4, 1, 3, 5]   2 > 4? no
[2, 4, 1, 3, 5]   4 > 1? yes, swap
[2, 1, 4, 3, 5]   4 > 3? yes, swap
[2, 1, 3, 4, 5]   ✔ the 4 is in its final place
```
**Pass 3:**
```
[2, 1, 3, 4, 5]   2 > 1? yes, swap
[1, 2, 3, 4, 5]   2 > 3? no
```
**Pass 4:** compares `1` and `2`, **no swaps** → the list is already sorted, so it stops early.

### The code, in plain English
```
for each pass (from the end towards the start):
    for each pair of neighbours up to the end of the pass:
        if the left one is bigger, swap them
    if there were no swaps in this pass, the list is sorted: stop
```

### What to watch in the visualizer
- **Green** bars appear **from right to left**: each pass locks one more element in place.
- The **yellow** pair always moves from left to right, one step at a time.
- It is usually one of the **last to finish**.

### When to use it
- **For learning.** It is the easiest algorithm to understand.
- In practice it is almost never the best choice. It is only reasonable for tiny or almost-sorted lists.

| Best case | Average case | Worst case | Extra memory | Stable |
|---|---|---|---|---|
| O(n) | O(n²) | O(n²) | O(1) | Yes |

</details>

<details>
<summary><b>2. Insertion Sort</b> — slides each element into the already-sorted part</summary>

### The idea
Split the list into two parts: the **left part, already sorted**, and the right part, still unsorted.
Take the next element from the unsorted part and **keep pushing it left** until it reaches its place.

**Analogy:** it is exactly how most people **sort playing cards in their hand**: pick up a new card and slide it into place among the cards that are already in order.

### Step by step with `[5, 2, 4, 1, 3]`
The `|` separates the sorted part (left) from what is left to do.
```
[5 | 2, 4, 1, 3]    take the 2: 2 < 5, push it left
[2, 5 | 4, 1, 3]    take the 4: 4 < 5, push; 4 > 2, stop
[2, 4, 5 | 1, 3]    take the 1: moves past the 5, the 4 and the 2
[1, 2, 4, 5 | 3]    take the 3: moves past the 5 and the 4; 3 > 2, stop
[1, 2, 3, 4, 5]     ✔
```

### The code, in plain English
```
for each element, starting from the second one:
    while it is smaller than its left neighbour:
        swap them (it moves one position to the left)
```

### What to watch in the visualizer
- The **light band** behind the bars is the sorted part, and it **grows from left to right**.
- Inside the band, the bars always form an increasing "staircase".
- Try it with an almost-sorted list: it becomes **very** fast.

### When to use it
- **Small lists** (a few dozen items): it is often faster than the "clever" algorithms because it is so simple.
- **Almost-sorted lists**: it gets close to O(n).
- **Data that arrives a little at a time**: each new item can be inserted straight into its place.
- It is used **inside** professional algorithms: Python's `sorted()` uses a hybrid algorithm
  (Timsort, and in recent versions a variant of it called Powersort) that sorts small chunks
  with Insertion Sort and then combines them the way Merge Sort does.

| Best case | Average case | Worst case | Extra memory | Stable |
|---|---|---|---|---|
| O(n) | O(n²) | O(n²) | O(1) | Yes |

</details>

<details>
<summary><b>3. Selection Sort</b> — picks the smallest of the rest, one at a time</summary>

### The idea
Find the **smallest element** in the whole list and put it in the first position.
Then find the smallest of what is left and put it in the second position. And so on.

**Analogy:** picking teams in gym class: you look at everyone who is left, pick the "best" one and add them to the line. Repeat.

### Step by step with `[5, 2, 4, 1, 3]`
```
[5, 2, 4, 1, 3]   smallest of all = 1, swap it into position 0
[1, 2, 4, 5, 3]   smallest of the rest [2, 4, 5, 3] = 2, already in place
[1, 2, 4, 5, 3]   smallest of the rest [4, 5, 3] = 3, swap it into position 2
[1, 2, 3, 5, 4]   smallest of the rest [5, 4] = 4, swap it into position 3
[1, 2, 3, 4, 5]   ✔
```

### The code, in plain English
```
for each position i:
    find the smallest element from i to the end
    swap that smallest element into position i
```

### What to watch in the visualizer
- **Green** bars appear **from left to right**, one at a time.
- It makes **lots of comparisons** (the counter climbs fast) but **very few swaps** (at most n − 1).
  Compare its swap counter with Bubble Sort's.
- It does **not** get faster on an almost-sorted list: it always looks at everything.

### When to use it
- When **writing/swapping is expensive** and comparing is cheap (e.g. memory that wears out with every write).
- For learning. In practice, Insertion Sort is usually the better of the simple algorithms.

| Best case | Average case | Worst case | Extra memory | Stable |
|---|---|---|---|---|
| O(n²) | O(n²) | O(n²) | O(1) | No |

</details>

<details>
<summary><b>4. Merge Sort</b> — splits in half and merges</summary>

### The idea
**Divide and conquer.**
1. **Divide** the list in half, and each half in half again, until you have lists of **1 element** (a list with 1 element is already sorted!).
2. **Merge** the small lists, always combining two sorted lists into one bigger sorted list.

The trick is that **merging two lists that are already sorted is easy**: compare the first item of each and take the smaller one.

**Analogy:** two piles of exams, each already in alphabetical order. To combine them, you look at the top exam of each pile and always take the one that comes first.

### Step by step with `[5, 2, 4, 1, 3]`
**Dividing:**
```
              [5, 2, 4, 1, 3]
             /               \
        [5, 2]              [4, 1, 3]
        /    \              /       \
      [5]    [2]          [4]      [1, 3]
                                   /    \
                                 [1]    [3]
```
**Merging (bottom up, left side first, just like the code):**
```
[5] + [2]            → [2, 5]
[1] + [3]            → [1, 3]
[4] + [1, 3]         → [1, 3, 4]
[2, 5] + [1, 3, 4]   → [1, 2, 3, 4, 5]  ✔
```
The last merge in detail:
```
left [2, 5]   right [1, 3, 4]   result
 2 vs 1 → take 1                [1]
 2 vs 3 → take 2                [1, 2]
 5 vs 3 → take 3                [1, 2, 3]
 5 vs 4 → take 4                [1, 2, 3, 4]
 the 5 is left over → copy it   [1, 2, 3, 4, 5]
```

### The code, in plain English
```
merge_sort(piece):
    if the piece has 0 or 1 elements: it is already sorted, return
    sort the left half    (recursive call)
    sort the right half   (recursive call)
    merge the two halves
```

### What to watch in the visualizer
- The **light band** shows the piece being worked on; it starts **small** and keeps **growing**.
- Small sorted "staircases" appear and get merged into bigger staircases.
- The **stack counter** goes up and down, and the **blue lines** in the code show the `merge_sort` calls that are waiting.
- During a merge you may briefly see **two identical bars**: a value is just being copied.

### When to use it
- When you need **guaranteed performance**: it is always O(n log n) and never degrades.
- When you need **stability** (equal elements keep their order).
- For **linked lists** and for **data that does not fit in memory** (external sorting: sort chunks, save them to disk, then merge them).
- Downside: it needs **extra memory** the size of the list to make the copies.

| Best case | Average case | Worst case | Extra memory | Stable |
|---|---|---|---|---|
| O(n log n) | O(n log n) | O(n log n) | O(n) | Yes |

</details>

<details>
<summary><b>5. Quick Sort</b> — separates smaller and bigger than a pivot</summary>

### The idea
Also **divide and conquer**, but in a different way:
1. Choose an element called the **pivot** (here, the last element of the piece).
2. **Partition**: move every element **smaller than the pivot to the left** and the bigger ones to the right.
   After that, **the pivot is already in its final position**!
3. Repeat the process (recursively) on the left side and on the right side.

**Analogy:** splitting a pile of exams using "M" as the reference: everything before M goes in one pile, everything after in another. Then split each pile again.

**Difference from Merge Sort:** Merge Sort splits "blindly" (in half) and does its work **when merging**.
Quick Sort does its work **when splitting** (partitioning) and then has nothing to merge.

### Step by step with `[5, 2, 4, 1, 3]`
**Partition with pivot = 3.** `i` marks where the next element smaller than the pivot goes.
```
[5, 2, 4, 1, 3]   5 < 3? no
[5, 2, 4, 1, 3]   2 < 3? yes, swap with position i=0 → [2, 5, 4, 1, 3], i=1
[2, 5, 4, 1, 3]   4 < 3? no
[2, 5, 4, 1, 3]   1 < 3? yes, swap with position i=1 → [2, 1, 4, 5, 3], i=2
put the pivot at position i=2                        → [2, 1, 3, 5, 4]
                                                             ✔ 3 is in its final place
```
Now repeat on both sides:
```
left  [2, 1] with pivot 1  → [1, 2]
right [5, 4] with pivot 4  → [4, 5]
result: [1, 2, 3, 4, 5]  ✔
```

### The code, in plain English
```
quick_sort(piece):
    if the piece has 0 or 1 elements: return
    p = partition(piece)        (the pivot ends up at position p)
    quick_sort(everything before p)
    quick_sort(everything after p)
```

### What to watch in the visualizer
- **Green** bars appear **scattered around**: each pivot jumps straight to its final position, wherever that is.
- The **light band** shows the piece being partitioned, and it keeps getting smaller.
- It is usually one of the **first to finish**.
- **Try this:** with an **already sorted** list, this version (pivot = last element) hits its **worst case**, because the pivot always lands at one end and the split is lopsided.

### When to use it
- It is one of the **fastest in practice** for in-memory data: it does little work per step and uses the CPU cache well.
- It is the basis of many real implementations, such as C's `qsort` and C++'s `std::sort`
  (which uses *Introsort*: Quick Sort that switches to Heap Sort if the recursion gets too deep, and to Insertion Sort for small pieces).
- Watch out for the worst case. Professional versions pick the pivot more cleverly (at random, or the median of three elements).
- It is not stable.

| Best case | Average case | Worst case | Extra memory | Stable |
|---|---|---|---|---|
| O(n log n) | O(n log n) | O(n²) | O(log n) (stack) | No |

</details>

<details>
<summary><b>6. Heap Sort</b> — always removes the largest from the top of a heap</summary>

### The idea
It uses a structure called a **heap**: a tree in which **every "parent" is bigger than its "children"**.
Because of that, **the largest element is always at the top** (position 0).

The tree is stored inside the list itself, with no pointers:
- the children of position `i` are at positions `2*i + 1` and `2*i + 2`.

```
list: [5, 3, 4, 1, 2]

tree:          5          (position 0)
             /   \
            3     4       (positions 1 and 2)
           / \
          1   2           (positions 3 and 4)
```

The algorithm has two phases:
1. **Build the heap** from the unsorted list.
2. Repeat: **swap the top (the largest) with the last element** of the heap, **shrink the heap** by 1
   and **"sift down"** the new top until it is back in the right place in the tree.

**"Sift down"** = compare with the children; if a child is bigger, swap with the biggest child and keep going down.

**Analogy:** a "king of the hill" contest: the strongest stays on top. You remove the champion, put anyone at the top, and that person keeps losing matches and moving down until they reach their level. The new strongest rises to the top.

### Step by step with `[5, 2, 4, 1, 3]`
**Phase 1 — build the heap:**
```
[5, 2, 4, 1, 3]   sift down the 2 (position 1): children 1 and 3, 3 is bigger, swap
[5, 3, 4, 1, 2]   sift down the 5 (position 0): children 3 and 4, 5 is already bigger
heap ready: [5, 3, 4, 1, 2]
```
**Phase 2 — repeatedly remove the largest** (the `|` separates the heap from the sorted part):
```
swap top and last:  [2, 3, 4, 1 | 5]   sift down the 2 → [4, 3, 2, 1 | 5]
swap top and last:  [1, 3, 2 | 4, 5]   sift down the 1 → [3, 1, 2 | 4, 5]
swap top and last:  [2, 1 | 3, 4, 5]   the 2 is already bigger than its child
swap top and last:  [1 | 2, 3, 4, 5]
result: [1, 2, 3, 4, 5]  ✔
```

### The code, in plain English
```
heap_sort(list):
    build the heap (sift down each "parent", from the bottom up)
    for end from n-1 down to 1:
        swap the top (largest) with position end
        sift down the new top, considering only the heap up to end

sift_down(root):
    while some child is bigger than the root:
        swap the root with the biggest child and move down there
```

### What to watch in the visualizer
- In the first phase the bars look "almost random", but the big ones move to the left (the top of the tree).
- In the second phase, **green** bars appear **from right to left** and the **light band** (the heap) **shrinks**.
- Comparisons jump far apart (position `i` with `2i+1`), so the yellow pair "hops" across the list.

### When to use it
- When you need **guaranteed O(n log n) with no extra memory** (Merge Sort needs memory, Quick Sort has a bad worst case).
- The **heap** structure on its own is very useful: **priority queues** (e.g. the next process to run, Dijkstra's algorithm) and
  **getting the k largest/smallest** items from a big list. In Python: the `heapq` module.
- In practice it is usually a bit slower than Quick Sort, and it is not stable.

| Best case | Average case | Worst case | Extra memory | Stable |
|---|---|---|---|---|
| O(n log n) | O(n log n) | O(n log n) | O(1) | No |

</details>

<details>
<summary><b>Overall comparison</b> — all of them side by side in one table</summary>

| Algorithm | Best | Average | Worst | Extra memory | Stable | In one sentence |
|---|---|---|---|---|---|---|
| Bubble Sort | O(n) | O(n²) | O(n²) | O(1) | Yes | Swaps neighbours until there is nothing left to swap |
| Insertion Sort | O(n) | O(n²) | O(n²) | O(1) | Yes | Slides each element into the already-sorted part |
| Selection Sort | O(n²) | O(n²) | O(n²) | O(1) | No | Picks the smallest of the rest, one at a time |
| Merge Sort | O(n log n) | O(n log n) | O(n log n) | O(n) | Yes | Splits in half and merges |
| Quick Sort | O(n log n) | O(n log n) | O(n²) | O(log n) | No | Separates smaller and bigger than a pivot |
| Heap Sort | O(n log n) | O(n log n) | O(n log n) | O(1) | No | Always removes the largest from the top of a heap |

**How much does this matter?** For a list of 1,000,000 items:
- O(n²) ≈ 1,000,000,000,000 operations (could take hours);
- O(n log n) ≈ 20,000,000 operations (a fraction of a second).

</details>

<details>
<summary><b>Which one should I use?</b> — when to use each one + exercises</summary>

- **Day to day in Python:** use `sorted(my_list)` or `my_list.sort()`. They are fast, stable and thoroughly tested.
  Writing these algorithms by hand is for **learning**, which is the goal of this project.
- **Small or almost-sorted list:** Insertion Sort.
- **You need stability or guaranteed performance:** Merge Sort.
- **Fastest on average, in memory:** Quick Sort (with a good pivot choice).
- **Guaranteed O(n log n) without using extra memory:** Heap Sort.
- **Swaps are very expensive:** Selection Sort.
- **To understand the idea of sorting:** Bubble Sort.

### Suggested exercises with the visualizer
1. Run it with **10 elements** at a very low speed, using the **→ key**, and follow each line of code.
2. Increase to **100 elements** (`+` key) and see the difference between the O(n²) and the O(n log n) algorithms.
3. Change how the list is generated in `criar_paineis` to an **already sorted** or **reversed** list and watch who gets better and who gets worse.
4. Change Quick Sort's pivot to the **middle element** and compare again with the already sorted list.

</details>
