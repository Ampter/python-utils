import math
from random import randint, sample

from manim import *


def make_chart(values):
    return BarChart(
        values=values,
        bar_names=[str(v) for v in values],
        y_range=[0, max(values)],
        bar_colors=["#58C4DD"],
    )


def paint(scene, chart, low, high, probe=None, found=None, run_time=0.6):
    anims = []
    for i, bar in enumerate(chart.bars):
        if i == found:
            color = "#00FF00"
        elif i == probe:
            color = "#FFFF00"
        elif low <= i <= high:
            color = "#58C4DD"
        else:
            color = "#555555"
        anims.append(bar.animate.set_fill(color, opacity=1))
    scene.play(*anims, run_time=run_time)


def show_text(scene, text, edge, old=None, run_time=0.25):
    t = Text(text).scale(0.7)
    t.to_edge(edge)
    if old is None:
        scene.play(Write(t, run_time=run_time))
    else:
        scene.play(ReplacementTransform(old, t, run_time=run_time))
    return t


def show_title(scene, text):
    title = Text(text).scale(0.6)
    title.to_edge(UP)
    scene.play(Write(title))
    return title


def reset(scene):
    if scene.mobjects:
        scene.play(*[FadeOut(m) for m in scene.mobjects])


def run_linear(scene, chart, values, target):
    show_title(scene, f"Linear search for {target} (unsorted)")
    n = len(values)
    found = None
    status = None
    for i in range(n):
        paint(scene, chart, 0, n - 1, probe=i)
        status = show_text(scene, f"Check index {i}, value {values[i]}", DOWN, status)
        scene.wait(0.4)
        if values[i] == target:
            found = i
            break
    if found is not None:
        paint(scene, chart, 0, n - 1, found=found)
        show_text(scene, f"Found target at index {found}", DOWN, status)
    scene.wait()


def run_binary(scene, chart, values, target):
    show_title(scene, f"Binary search for {target}")
    low, high = 0, len(values) - 1
    steps = 0
    status = None
    while low <= high:
        mid = (low + high) // 2
        steps += 1
        paint(scene, chart, low, high, probe=mid)
        status = show_text(
            scene, f"Mid = index {mid}, value {values[mid]}", DOWN, status
        )
        scene.wait(0.5)
        if values[mid] == target:
            paint(scene, chart, low, high, found=mid)
            show_text(scene, f"Found target on step {steps}", DOWN, status)
            break
        elif values[mid] < target:
            low = mid + 1
        else:
            high = mid - 1
    scene.wait()


def run_jump(scene, chart, values, target):
    show_title(scene, f"Jump search for {target}")
    n = len(values)
    step = int(math.sqrt(n))
    prev = 0
    status = None
    while True:
        k = min(prev + step, n) - 1
        paint(scene, chart, prev, k, probe=k)
        status = show_text(scene, f"Jump to index {k}, value {values[k]}", DOWN, status)
        scene.wait(0.5)
        if values[k] >= target or k == n - 1:
            break
        prev = k + 1

    found = None
    for i in range(prev, k + 1):
        paint(scene, chart, prev, k, probe=i)
        status = show_text(
            scene, f"Linear scan: index {i}, value {values[i]}", DOWN, status
        )
        scene.wait(0.4)
        if values[i] == target:
            found = i
            break
    if found is not None:
        paint(scene, chart, prev, k, found=found)
        show_text(scene, f"Found target at index {found}", DOWN, status)
    scene.wait()


def run_interpolation(scene, chart, values, target):
    title = show_title(scene, f"Interpolation search for {target}")
    formula = Text(
        "pos = low + (target - v[low]) * (high - low) / (v[high] - v[low])"
    ).scale(0.4)
    formula.next_to(title, DOWN)
    scene.play(Write(formula))
    scene.wait()

    low, high = 0, len(values) - 1
    steps = 0
    found = None
    status = None
    while low <= high and values[low] <= target <= values[high]:
        if values[high] == values[low]:
            pos = low
        else:
            pos = low + (target - values[low]) * (high - low) // (
                values[high] - values[low]
            )
        steps += 1
        paint(scene, chart, low, high, probe=pos)
        status = show_text(
            scene, f"Estimate index {pos}, value {values[pos]}", DOWN, status
        )
        scene.wait(0.5)
        if values[pos] == target:
            found = pos
            break
        elif values[pos] < target:
            low = pos + 1
        else:
            high = pos - 1

    if found is not None:
        paint(scene, chart, low, high, found=found)
        show_text(scene, f"Found target on step {steps}", DOWN, status)
    scene.wait()
    scene.play(FadeOut(formula))


class main(Scene):
    def construct(self):
        # One random dataset and one target, shared by all four searches
        values = sample(range(1, 101), 20)  # distinct, unsorted
        target = values[randint(0, len(values) - 1)]

        # Linear search runs on the unsorted data
        chart = make_chart(values)
        self.play(Create(chart))
        self.wait()
        run_linear(self, chart, values, target)
        reset(self)

        # The other three need sorted data, so sort the same numbers
        sorted_values = sorted(values)
        chart = make_chart(sorted_values)
        show_title(self, "Sorting the same values for the other searches")
        self.play(Create(chart))
        self.wait()
        reset(self)
        chart = make_chart(sorted_values)
        self.play(Create(chart))
        self.wait()

        run_binary(self, chart, sorted_values, target)
        reset(self)

        self.play(Create(chart := make_chart(sorted_values)))
        run_jump(self, chart, sorted_values, target)
        reset(self)

        self.play(Create(chart := make_chart(sorted_values)))
        run_interpolation(self, chart, sorted_values, target)
        reset(self)
