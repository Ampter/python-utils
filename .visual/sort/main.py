from random import sample

from manim import *

from util import sort

N = 100
SCALE = 0.0033
BAR_W = 0.04
SPACING = 0.5
BASE_Y = -2.8

BASE = "#58C4DD"
WRITE = "#FF6B6B"
DONE = "#83C167"

LOG = []


class Recorder(list):
    def __init__(self, iterable=()):
        super().__init__(iterable)
        self.dirty = set()

    def _flush(self):
        if self.dirty:
            LOG.append((list.copy(self), frozenset(self.dirty)))
            self.dirty = set()

    def __getitem__(self, key):
        self._flush()
        return super().__getitem__(key)

    def __setitem__(self, key, value):
        super().__setitem__(key, value)
        if isinstance(key, slice):
            self.dirty.update(range(*key.indices(len(self))))
        else:
            self.dirty.add(key)

    def __iter__(self):
        self._flush()
        return super().__iter__()


_orig_counting = sort.counting


def _traced_counting(arr, exp):
    out = _orig_counting(arr, exp)
    rec = Recorder(out)
    rec.dirty = set(range(len(out)))
    return rec


sort.counting = _traced_counting


def x_at(i):
    return (i - (N - 1) / 2) * SPACING


def bar_for(i, v, color):
    h = v * SCALE
    r = Rectangle(
        width=BAR_W, height=h, fill_color=color, fill_opacity=1, stroke_width=0
    )
    r.move_to((x_at(i), BASE_Y + h / 2, 0.0))
    return r


def play_frame(scene, bars, snapshot, dirty, run_time):
    anims = []
    for i, v in enumerate(snapshot):
        color = WRITE if i in dirty else BASE
        anims.append(Transform(bars[i], bar_for(i, v, color)))
    scene.play(*anims, run_time=run_time)


def run_sort(scene, name, values, fn, step_time=0.08):
    LOG.clear()
    rec = Recorder(values)
    out = fn(rec)
    if out is None:
        out = rec
    if isinstance(out, Recorder):
        out._flush()
    steps = list(LOG)
    final = list(out)
    LOG.clear()

    title = Text(name, font_size=36).to_edge(UP)
    bars = [bar_for(i, v, BASE) for i, v in enumerate(values)]
    group = VGroup(*bars)
    scene.play(FadeIn(group), Write(title))

    for snap, dirty in steps:
        play_frame(scene, bars, snap, dirty, step_time)

    scene.play(
        *[Transform(bars[i], bar_for(i, v, DONE)) for i, v in enumerate(final)],
        run_time=0.5,
    )
    scene.wait(0.5)
    scene.play(FadeOut(group), FadeOut(title))


SORTS = [
    ("Bubble sort", sort.bubble),
    ("Selection sort", sort.selection),
    ("Insertion sort", sort.insertion),
    ("Merge sort", sort.merge),
    ("Quick sort", sort.quick),
    ("Radix sort", sort.radix),
    ("Min-max sweep sort", sort.min_max_sweep_sort),
]


class SortComparison(Scene):
    def construct(self):
        values = sample(range(1, 2001), N)
        for name, fn in SORTS:
            run_sort(self, name, values, fn)
