# Python 3
import timeit
import random
import statistics as stats
from typing import List, Callable, Tuple


# --- Sorting algorithms ---
def insertion_sort(a: List[int]) -> List[int]:
    arr = a[:]  # make a copy to avoid modifying input
    for i in range(1, len(arr)):
        key = arr[i]
        j = i - 1
        while j >= 0 and arr[j] > key:
            arr[j + 1] = arr[j]
            j -= 1
        arr[j + 1] = key
    return arr


def merge_sort(a: List[int]) -> List[int]:
    # top-down recursive merge sort
    if len(a) <= 1:
        return a[:]
    mid = len(a) // 2
    left = merge_sort(a[:mid])
    right = merge_sort(a[mid:])
    # merge two sorted halves
    i = j = 0
    out = []
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            out.append(left[i])
            i += 1
        else:
            out.append(right[j])
            j += 1
    if i < len(left):
        out.extend(left[i:])
    if j < len(right):
        out.extend(right[j:])
    return out


def timsort(a: List[int]) -> List[int]:
    # Python's built-in Timsort
    return sorted(a)


# --- Data generators ---
def gen_random(n: int, seed: int = 42) -> List[int]:
    rng = random.Random(seed)
    return [rng.randint(-(10**9), 10**9) for _ in range(n)]


def gen_sorted(n: int) -> List[int]:
    return list(range(n))


def gen_reversed(n: int) -> List[int]:
    return list(range(n, 0, -1))


def gen_almost_sorted(n: int, swaps: int = 10, seed: int = 42) -> List[int]:
    """Generate an almost sorted array by doing a few random swaps."""
    arr = list(range(n))
    rng = random.Random(seed)
    for _ in range(min(swaps, max(1, n // 100))):
        i, j = rng.randrange(n), rng.randrange(n)
        arr[i], arr[j] = arr[j], arr[i]
    return arr


# --- Timing helper using timeit ---
def time_algo(
    algo: Callable[[List[int]], List[int]], data: List[int], repeat: int = 5
) -> Tuple[float, float, float]:
    """
    Return (mean_ms, stdev_ms, best_ms) for repeat runs of the algorithm.
    """
    stmt = "algo(data_copy)"
    # no setup string with import — we just prepare a copy inside globals
    globals_dict = {"algo": algo, "data_copy": data[:]}
    times = timeit.repeat(stmt=stmt, repeat=repeat, number=1, globals=globals_dict)
    times_ms = [t * 1000 for t in times]
    return (stats.mean(times_ms), stats.pstdev(times_ms), min(times_ms))


def main():
    algorithms = {
        "InsertionSort (O(n^2))": insertion_sort,
        "MergeSort (O(n log n))": merge_sort,
        "Timsort built-in": timsort,
    }
    datasets = {
        "random": gen_random,
        "sorted": gen_sorted,
        "reversed": gen_reversed,
        "almost_sorted": lambda n: gen_almost_sorted(n, swaps=max(10, n // 100)),
    }
    # Array sizes (small enough to run quickly but large enough to see differences)
    sizes = [500, 1_000, 2_000, 5_000, 10_000]
    repeat = 5

    print(
        f"{'n':>7}  {'dataset':<14}  {'algorithm':<24}  {'mean(ms)':>9}  {'stdev':>7}  {'best(ms)':>9}"
    )
    print("-" * 70)

    for n in sizes:
        for dname, gen in datasets.items():
            data = gen(n)
            for aname, algo in algorithms.items():
                mean_ms, stdev_ms, best_ms = time_algo(algo, data, repeat=repeat)
                print(
                    f"{n:7d}  {dname:<14}  {aname:<24}  {mean_ms:9.3f}  {stdev_ms:7.3f}  {best_ms:9.3f}"
                )


if __name__ == "__main__":
    main()


"""
Висновки

Теоретичні оцінки підтверджуються емпірично:

Insertion sort має складність O(n²) і різко сповільнюється на масивах від ~2–5 тис. елементів (придатний лише для дуже малих або майже відсортованих даних).

Merge sort стабільний із O(n log n) на будь-яких даних; показує рівні часи на random, reversed, sorted.

Timsort (вбудований sorted/.sort()) має O(n log n) у гіршому випадку, але адаптивний:

На sorted і almost_sorted працює дуже швидко, бо виявляє вже відсортовані підпослідовності (runs) та оперує з ними.

На random/reversed — як мінімум не повільніший за чистий mergesort і часто швидший завдяки різним мікрооптимізаціям (у т.ч. використанню вставок на малих фрагментах).

Чому Timsort поєднує злиття та вставки:

На малих підмасивах insertion sort практично найкращий (низькі константи).

На великих масштабах — ефективне злиття (merge-подібні кроки).

Така комбінація робить Timsort стабільним, адаптивним і швидким на реальних даних (особливо майже відсортованих).

Практичний висновок:

Саме завдяки цим властивостям програмісти у більшості випадків використовують вбудовані sorted/.sort(), а не реалізують власні сортери: це швидше, надійніше й безпечніше.

Підсумок: Timsort зазвичай перемагає або не поступається альтернативам на реальних наборах даних; insertion sort корисний лише для дуже малих/майже відсортованих фрагментів; merge sort — надійний еталон O(n log n), але без адаптивних переваг Timsort.
"""
