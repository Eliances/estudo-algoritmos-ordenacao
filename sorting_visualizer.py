"""
Sorting algorithm visualizer: 6 algorithms side by side.

  Bubble Sort, Merge Sort, Quick Sort, Insertion Sort, Selection Sort, Heap Sort

They all get the SAME random list and move at the SAME pace:
each "step" = 1 operation (a comparison, a swap/write or a split).

Below each chart you can see the Python code of the function that is running,
with the current line highlighted in yellow. Blue lines are the "outer" calls
that are still waiting (the call stack / recursion).
The code on screen is read from THIS file (with the `inspect` module), so if
you change an algorithm here, the screen shows your version.

Install:   pip install pygame
Run:       python sorting_visualizer.py

Controls:
  SPACE            pause / resume
  UP / DOWN        faster / slower
  RIGHT (paused)   advance one step at a time
  F                toggle between bars and circles (shapes)
  R                new random list (restarts all of them)
  + / -            more / fewer elements (restarts)
  ESC              quit
  (the window can be resized)
"""

import inspect
import random

import pygame

# ---------------------------------------------------------------------------
# Settings
# ---------------------------------------------------------------------------
FPS = 60
INITIAL_COUNT = 30
COLUMNS, ROWS = 3, 2

BG_COLOR = (24, 26, 33)
CELL_COLOR = (30, 33, 42)
TEXT_COLOR = (230, 230, 230)
DIM_TEXT_COLOR = (150, 155, 170)
NORMAL_COLOR = (100, 150, 230)
COMPARING_COLOR = (240, 200, 60)   # yellow: elements being compared
SWAPPING_COLOR = (235, 80, 80)     # red: element being moved/written
SORTED_COLOR = (90, 200, 120)      # green: already in its final position
RANGE_COLOR = (42, 48, 66)         # part of the list the algorithm works on
CODE_BG_COLOR = (18, 19, 25)
CURRENT_LINE_COLOR = (110, 90, 20) # line running right now
STACK_LINE_COLOR = (35, 50, 85)    # calls that are waiting (recursion)
DEF_COLOR = (120, 170, 255)

# Delay between steps in milliseconds (UP/DOWN move through this list)
SPEEDS = [1000, 600, 300, 150, 80, 40, 20, 10, 5, 2, 0]


# ---------------------------------------------------------------------------
# Algorithms
#
# Each algorithm is a GENERATOR: instead of sorting everything at once, it
# does a little piece of work and uses `yield` to hand control back to the
# screen so it can draw. What it yields is a dict saying which indices to
# highlight.
#
# Convention for the code panel: the `yield {...}` comes right BEFORE the
# line that performs the operation, so the highlighted line is the one about
# to run. The `state[...]` and `yield {...}` lines are just "instrumentation"
# and are hidden on screen; `yield from` is shown as a normal function call.
# ---------------------------------------------------------------------------

# --- Bubble Sort: compares neighbours and swaps; the largest "bubbles up" ---
def bubble_sort(items, state):
    n = len(items)
    for end in range(n - 1, 0, -1):
        swapped = False
        for i in range(end):
            state["comparisons"] += 1
            yield {"comparing": (i, i + 1)}
            if items[i] > items[i + 1]:
                state["swaps"] += 1
                yield {"swapping": (i, i + 1)}
                items[i], items[i + 1] = items[i + 1], items[i]
                swapped = True
        state["sorted"].add(end)
        if not swapped:
            break


# --- Merge Sort: split in half until single items remain, then merge ---
def merge_sort(items, state, start, end):
    if end - start <= 1:
        return
    yield {"range": (start, end)}
    middle = (start + end) // 2
    yield from merge_sort(items, state, start, middle)
    yield from merge_sort(items, state, middle, end)
    yield from merge(items, state, start, middle, end)


def merge(items, state, start, middle, end):
    left, right = items[start:middle], items[middle:end]
    i = j = 0
    k = start
    while i < len(left) and j < len(right):
        state["comparisons"] += 1
        yield {"comparing": (start + i, middle + j), "range": (start, end)}
        if left[i] <= right[j]:
            state["swaps"] += 1
            yield {"swapping": (k,), "range": (start, end)}
            items[k] = left[i]
            i += 1
        else:
            state["swaps"] += 1
            yield {"swapping": (k,), "range": (start, end)}
            items[k] = right[j]
            j += 1
        k += 1
    for value in left[i:] + right[j:]:
        state["swaps"] += 1
        yield {"swapping": (k,), "range": (start, end)}
        items[k] = value
        k += 1


# --- Quick Sort: pick a pivot, smaller ones to the left, bigger to the right ---
def quick_sort(items, state, start, end):
    if start >= end:
        if start == end:
            state["sorted"].add(start)
        return
    p = yield from partition(items, state, start, end)
    yield from quick_sort(items, state, start, p - 1)
    yield from quick_sort(items, state, p + 1, end)


def partition(items, state, start, end):
    pivot = items[end]
    i = start
    for j in range(start, end):
        state["comparisons"] += 1
        yield {"comparing": (j, end), "range": (start, end + 1)}
        if items[j] < pivot:
            state["swaps"] += 1
            yield {"swapping": (i, j), "range": (start, end + 1)}
            items[i], items[j] = items[j], items[i]
            i += 1
    state["swaps"] += 1
    yield {"swapping": (i, end), "range": (start, end + 1)}
    items[i], items[end] = items[end], items[i]
    state["sorted"].add(i)
    return i


# --- Insertion Sort: take the next item and keep pushing it to the left ---
def insertion_sort(items, state):
    for i in range(1, len(items)):
        j = i
        while j > 0:
            state["comparisons"] += 1
            yield {"comparing": (j - 1, j), "range": (0, i + 1)}
            if items[j - 1] <= items[j]:
                break
            state["swaps"] += 1
            yield {"swapping": (j - 1, j), "range": (0, i + 1)}
            items[j - 1], items[j] = items[j], items[j - 1]
            j -= 1


# --- Selection Sort: find the smallest of the rest, put it in the next slot ---
def selection_sort(items, state):
    n = len(items)
    for i in range(n - 1):
        smallest = i
        for j in range(i + 1, n):
            state["comparisons"] += 1
            yield {"comparing": (smallest, j)}
            if items[j] < items[smallest]:
                smallest = j
        if smallest != i:
            state["swaps"] += 1
            yield {"swapping": (i, smallest)}
            items[i], items[smallest] = items[smallest], items[i]
        state["sorted"].add(i)


# --- Heap Sort: build a heap (largest on top) and keep removing the top ---
def heap_sort(items, state):
    n = len(items)
    for i in range(n // 2 - 1, -1, -1):
        yield from sift_down(items, state, i, n)
    for end in range(n - 1, 0, -1):
        state["swaps"] += 1
        yield {"swapping": (0, end)}
        items[0], items[end] = items[end], items[0]
        state["sorted"].add(end)
        yield from sift_down(items, state, 0, end)


def sift_down(items, state, root, size):
    while True:
        largest = root
        left, right = 2 * root + 1, 2 * root + 2
        if left < size:
            state["comparisons"] += 1
            yield {"comparing": (left, largest), "range": (0, size)}
            if items[left] > items[largest]:
                largest = left
        if right < size:
            state["comparisons"] += 1
            yield {"comparing": (right, largest), "range": (0, size)}
            if items[right] > items[largest]:
                largest = right
        if largest == root:
            return
        state["swaps"] += 1
        yield {"swapping": (root, largest), "range": (0, size)}
        items[root], items[largest] = items[largest], items[root]
        root = largest


# Name on screen, how to start the generator, and which functions to show
ALGORITHMS = [
    ("Bubble Sort", lambda l, s: bubble_sort(l, s), [bubble_sort]),
    ("Merge Sort", lambda l, s: merge_sort(l, s, 0, len(l)),
     [merge_sort, merge]),
    ("Quick Sort", lambda l, s: quick_sort(l, s, 0, len(l) - 1),
     [quick_sort, partition]),
    ("Insertion Sort", lambda l, s: insertion_sort(l, s), [insertion_sort]),
    ("Selection Sort", lambda l, s: selection_sort(l, s), [selection_sort]),
    ("Heap Sort", lambda l, s: heap_sort(l, s), [heap_sort, sift_down]),
]


# ---------------------------------------------------------------------------
# Source code shown on screen
# ---------------------------------------------------------------------------
def is_instrumentation(text):
    s = text.strip()
    return (not s or s.startswith("#") or s.startswith("state[")
            or s.startswith("yield {"))


class SourceCode:
    """Reads the real code of the functions and builds a map
    (function, line number in the file) -> line shown on screen."""

    def __init__(self, functions):
        self.lines = []         # list of (text, is_def)
        self.line_map = {}
        for function in functions:
            if self.lines:
                self.lines.append(("", False))
            source, first = inspect.getsourcelines(function)
            code = function.__code__
            pending = []
            last_visible = None
            for k, text in enumerate(source):
                number = first + k
                if is_instrumentation(text):
                    # hidden line: points to the next visible line
                    pending.append(number)
                    continue
                text = (text.rstrip().replace("yield from ", "")
                        .replace(", state", ""))
                idx = len(self.lines)
                self.lines.append((text, text.startswith("def ")))
                for n in pending + [number]:
                    self.line_map[(code, n)] = idx
                pending = []
                last_visible = idx
            for n in pending:
                self.line_map[(code, n)] = last_visible


# ---------------------------------------------------------------------------
# A "panel" = one algorithm running on its own copy of the list
# ---------------------------------------------------------------------------
class Panel:
    def __init__(self, name, start, functions, values):
        self.name = name
        self.items = list(values)           # its own copy
        self.state = {"comparisons": 0, "swaps": 0, "sorted": set()}
        self.generator = start(self.items, self.state)
        self.code = SourceCode(functions)
        self.highlight = {}
        self.finished = False
        self.steps = 0
        self.place = None

    def step(self):
        """Advances the algorithm by one operation."""
        if self.finished:
            return
        try:
            self.highlight = next(self.generator)
            self.steps += 1
        except StopIteration:
            self.finished = True
            self.highlight = {}

    def call_stack(self):
        """Follows the chain of `yield from` down to the innermost function
        and returns the (on-screen) line where each call is paused."""
        lines = []
        g = self.generator
        while g is not None and g.gi_frame is not None:
            frame = g.gi_frame
            idx = self.code.line_map.get((frame.f_code, frame.f_lineno))
            if idx is not None:
                lines.append(idx)
            g = g.gi_yieldfrom if inspect.isgenerator(g.gi_yieldfrom) else None
        return lines

    # ----------------------------------------------------------------- drawing
    def draw(self, screen, r, fonts, shapes_mode, maximum, code_fraction):
        title_font, info_font, code_font = fonts
        pygame.draw.rect(screen, CELL_COLOR, r, border_radius=6)

        # Header
        x, y = r.x + 10, r.y + 6
        title = self.name
        if self.finished:
            title += f"   DONE! {ordinal(self.place)} place"
        title_color = SORTED_COLOR if self.finished else TEXT_COLOR
        screen.blit(title_font.render(title, True, title_color), (x, y))
        y += title_font.get_linesize()
        stack = self.call_stack()
        info = (f"Steps: {self.steps}   Comparisons: "
                f"{self.state['comparisons']}   Swaps/writes: "
                f"{self.state['swaps']}   Stack: {len(stack)}")
        screen.blit(info_font.render(info, True, DIM_TEXT_COLOR), (x, y))
        y += info_font.get_linesize() + 4

        remaining = r.bottom - 6 - y
        code_height = int(remaining * code_fraction)
        bars = pygame.Rect(r.x + 8, y, r.width - 16,
                           remaining - code_height - 6)
        code = pygame.Rect(r.x + 8, bars.bottom + 6, r.width - 16,
                           code_height)
        self.draw_bars(screen, bars, shapes_mode, maximum)
        self.draw_code(screen, code, code_font, stack)

    def draw_bars(self, screen, a, shapes_mode, maximum):
        n = len(self.items)
        item_width = a.width / n

        work_range = self.highlight.get("range")
        if work_range and not self.finished:
            x0 = a.x + work_range[0] * item_width
            x1 = a.x + work_range[1] * item_width
            pygame.draw.rect(screen, RANGE_COLOR, (x0, a.y, x1 - x0, a.height))

        comparing = set(self.highlight.get("comparing", ()))
        swapping = set(self.highlight.get("swapping", ()))

        for idx, value in enumerate(self.items):
            if idx in swapping:
                color = SWAPPING_COLOR
            elif idx in comparing:
                color = COMPARING_COLOR
            elif self.finished or idx in self.state["sorted"]:
                color = SORTED_COLOR
            else:
                color = NORMAL_COLOR

            ratio = value / maximum
            x = a.x + idx * item_width
            if shapes_mode:
                radius = max(2, ratio * min(item_width / 2 - 1, a.height / 2))
                cx = int(x + item_width / 2)
                cy = int(a.bottom - radius)
                pygame.draw.circle(screen, color, (cx, cy), int(radius))
            else:
                h = ratio * a.height
                pygame.draw.rect(screen, color, (x + 1, a.bottom - h,
                                                 max(1, item_width - 2), h))

    def draw_code(self, screen, a, font, stack):
        pygame.draw.rect(screen, CODE_BG_COLOR, a, border_radius=4)
        screen.set_clip(a)
        line_height = font.get_linesize()
        current = stack[-1] if stack and not self.finished else None
        waiting = set(stack[:-1]) if not self.finished else set()

        # Auto-scroll: if it doesn't all fit, keep the current line centered
        total = len(self.code.lines)
        fit = max(1, (a.height - 6) // line_height)
        first = 0
        if total > fit and current is not None:
            first = min(max(0, current - fit // 2), total - fit)

        for i, (text, is_def) in enumerate(self.code.lines):
            if i < first:
                continue
            y = a.y + 3 + (i - first) * line_height
            if i == current:
                pygame.draw.rect(screen, CURRENT_LINE_COLOR,
                                 (a.x, y, a.width, line_height))
            elif i in waiting:
                pygame.draw.rect(screen, STACK_LINE_COLOR,
                                 (a.x, y, a.width, line_height))
            prefix = "> " if i == current else "  "
            color = DEF_COLOR if is_def else TEXT_COLOR
            screen.blit(font.render(prefix + text, True, color), (a.x + 4, y))
        screen.set_clip(None)


def ordinal(n):
    if 10 <= n % 100 <= 20:
        return f"{n}th"
    return f"{n}{ {1: 'st', 2: 'nd', 3: 'rd'}.get(n % 10, 'th') }"


# ---------------------------------------------------------------------------
# Main program
# ---------------------------------------------------------------------------
def create_panels(count):
    values = [random.randint(1, 100) for _ in range(count)]
    return [Panel(name, start, functions, values)
            for name, start, functions in ALGORITHMS], max(values)


_font_cache = {}


def font(name, size, bold=False):
    key = (name, size, bold)
    if key not in _font_cache:
        _font_cache[key] = pygame.font.SysFont(name, size, bold=bold)
    return _font_cache[key]


MONO = "dejavusansmono,consolas,menlo,couriernew,monospace"
CODE_FRACTION = 0.66   # how much of the cell (below the title) is code


def compute_layout(width, height, panels):
    """Splits the window into a 3x2 grid and picks a font size for the
    code that fits in the cell."""
    top = 34
    cell_w = (width - 10) // COLUMNS
    cell_h = (height - top - 5) // ROWS
    cells = []
    for k in range(len(panels)):
        col, row = k % COLUMNS, k // COLUMNS
        cells.append(pygame.Rect(5 + col * cell_w + 3, top + row * cell_h + 3,
                                 cell_w - 6, cell_h - 6))

    max_lines = max(len(p.code.lines) for p in panels)
    max_chars = max(len(t) for p in panels for t, _ in p.code.lines) + 2
    info_size = max(10, min(15, cell_w // 38))
    title_size = info_size + 5
    code_height = (cell_h - 6 - 12 - (title_size + 5) - (info_size + 8)) * CODE_FRACTION
    # Largest font (up to 15) where the longest line fits the width.
    # If the code doesn't fit the height, we accept shrinking down to 12;
    # below that it becomes unreadable, so the code scrolls on its own instead.
    size = 15
    while size > 8 and font(MONO, size).size("M" * max_chars)[0] > cell_w - 30:
        size -= 1
    while (size > 12 and
           font(MONO, size).get_linesize() * max_lines + 6 > code_height):
        size -= 1
    fonts = (font("arial", title_size, True), font("arial", info_size),
             font(MONO, size))
    return cells, fonts


def main():
    pygame.init()
    info = pygame.display.Info()
    width = min(1800, info.current_w - 40) if info.current_w > 0 else 1600
    height = min(1050, info.current_h - 90) if info.current_h > 0 else 950
    screen = pygame.display.set_mode((width, height), pygame.RESIZABLE)
    pygame.display.set_caption("Sorting algorithm visualizer")
    clock = pygame.time.Clock()

    count = INITIAL_COUNT
    panels, maximum = create_panels(count)
    speed_idx = 4                   # starts at 80 ms per step
    paused = True                   # starts paused: press SPACE
    shapes_mode = False
    accumulated = 0
    finished_count = 0

    running = True
    while running:
        dt = clock.tick(FPS)

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            elif event.type == pygame.KEYDOWN:
                restart = False
                if event.key == pygame.K_ESCAPE:
                    running = False
                elif event.key == pygame.K_SPACE:
                    paused = not paused
                elif event.key == pygame.K_UP:
                    speed_idx = min(speed_idx + 1, len(SPEEDS) - 1)
                elif event.key == pygame.K_DOWN:
                    speed_idx = max(speed_idx - 1, 0)
                elif event.key == pygame.K_RIGHT and paused:
                    for p in panels:
                        p.step()
                elif event.key == pygame.K_f:
                    shapes_mode = not shapes_mode
                elif event.key == pygame.K_r:
                    restart = True
                elif event.key in (pygame.K_PLUS, pygame.K_EQUALS,
                                   pygame.K_KP_PLUS):
                    count = min(count + 10, 200)
                    restart = True
                elif event.key in (pygame.K_MINUS, pygame.K_KP_MINUS):
                    count = max(count - 10, 10)
                    restart = True
                if restart:
                    panels, maximum = create_panels(count)
                    paused, finished_count = True, 0

        # Advance ALL algorithms together, at the same pace
        if not paused:
            delay = SPEEDS[speed_idx]
            accumulated += dt
            if delay == 0:
                steps = 50                       # maximum speed
                accumulated = 0
            else:
                steps = int(accumulated // delay)
                accumulated -= steps * delay
            for _ in range(steps):
                for p in panels:
                    p.step()
        else:
            accumulated = 0

        # Finishing order (those finishing on the same step share a place)
        newly_done = [p for p in panels if p.finished and p.place is None]
        for p in newly_done:
            p.place = finished_count + 1
        finished_count += len(newly_done)

        # Drawing
        width, height = screen.get_size()
        cells, fonts = compute_layout(width, height, panels)
        screen.fill(BG_COLOR)
        status = "PAUSED (SPACE to start)" if paused else "RUNNING"
        header = (f"{status}   |   Delay: {SPEEDS[speed_idx]} ms/step   |   "
                  f"{count} elements   |   Up/Down: speed   "
                  f"Right: 1 step   F: shapes   R: new list   +/-: count")
        screen.blit(fonts[1].render(header, True, TEXT_COLOR), (10, 9))
        for p, cell in zip(panels, cells):
            p.draw(screen, cell, fonts, shapes_mode, maximum, CODE_FRACTION)

        pygame.display.flip()

    pygame.quit()


if __name__ == "__main__":
    main()
