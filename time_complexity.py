"""
作業 1：時間複雜度的實證觀察
Empirical Observation of Time Complexity

實作三種演算法並觀察其執行時間隨輸入量增長的行為：
  - 線性掃描（Array Sum）     → O(n)
  - 合併排序（Merge Sort）    → O(n log n)
  - 插入排序（Insertion Sort）→ O(n²)
"""

import time
import random


# ──────────────────────────────────────────────
#  演算法實作
# ──────────────────────────────────────────────

def array_sum(arr: list[int]) -> int:
    """線性掃描陣列求和 — O(n)"""
    total = 0
    for x in arr:
        total += x
    return total


def merge_sort(arr: list[int]) -> list[int]:
    """合併排序 — O(n log n)"""
    if len(arr) <= 1:
        return arr

    mid = len(arr) // 2
    left = merge_sort(arr[:mid])
    right = merge_sort(arr[mid:])
    return _merge(left, right)


def _merge(left: list[int], right: list[int]) -> list[int]:
    result: list[int] = []
    i = j = 0
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1
    result.extend(left[i:])
    result.extend(right[j:])
    return result


def insertion_sort(arr: list[int]) -> list[int]:
    """插入排序 — O(n²)"""
    a = arr[:]          # 不修改原始資料
    for i in range(1, len(a)):
        key = a[i]
        j = i - 1
        while j >= 0 and a[j] > key:
            a[j + 1] = a[j]
            j -= 1
        a[j + 1] = key
    return a


# ──────────────────────────────────────────────
#  計時工具
# ──────────────────────────────────────────────

def measure_time(func, arr: list[int]) -> float:
    """回傳函式執行時間（毫秒）"""
    start = time.perf_counter()
    func(arr)
    end = time.perf_counter()
    return (end - start) * 1000          # ms


# ──────────────────────────────────────────────
#  主程式
# ──────────────────────────────────────────────

def main():
    # 各演算法使用不同輸入大小（Python 比 Java 慢，插入排序 O(n²) 保守設定）
    sizes_on      = [10_000, 50_000, 100_000, 200_000, 400_000, 800_000]   # O(n)
    sizes_onlogn  = [10_000, 50_000, 100_000, 200_000, 400_000, 800_000]   # O(n log n)
    sizes_on2     = [1_000,  2_000,   4_000,   8_000,  16_000]             # O(n²)

    col_w_n  = 12
    col_w_t  = 16

    # ── O(n)：Array Sum ──────────────────────────────
    print("\n" + "=" * 50)
    print("  [O(n)]  線性掃描 — Array Sum")
    print("=" * 50)
    print(f"{'n':>{col_w_n}}{'時間 (ms)':>{col_w_t}}")
    print("-" * (col_w_n + col_w_t))
    prev = None
    for n in sizes_on:
        data = random.sample(range(n * 10), n)
        t = measure_time(array_sum, data)
        ratio = f"  (×{t/prev:.2f})" if prev else ""
        print(f"{n:>{col_w_n},}{t:>{col_w_t}.3f}{ratio}")
        prev = t

    # ── O(n log n)：Merge Sort ───────────────────────
    print("\n" + "=" * 50)
    print("  [O(n log n)]  合併排序 — Merge Sort")
    print("=" * 50)
    print(f"{'n':>{col_w_n}}{'時間 (ms)':>{col_w_t}}")
    print("-" * (col_w_n + col_w_t))
    prev = None
    for n in sizes_onlogn:
        data = random.sample(range(n * 10), n)
        t = measure_time(merge_sort, data)
        ratio = f"  (×{t/prev:.2f})" if prev else ""
        print(f"{n:>{col_w_n},}{t:>{col_w_t}.3f}{ratio}")
        prev = t

    # ── O(n²)：Insertion Sort ────────────────────────
    print("\n" + "=" * 50)
    print("  [O(n²)]  插入排序 — Insertion Sort")
    print("=" * 50)
    print(f"{'n':>{col_w_n}}{'時間 (ms)':>{col_w_t}}")
    print("-" * (col_w_n + col_w_t))
    prev = None
    for n in sizes_on2:
        data = random.sample(range(n * 10), n)
        t = measure_time(insertion_sort, data)
        ratio = f"  (×{t/prev:.2f})" if prev else ""
        print(f"{n:>{col_w_n},}{t:>{col_w_t}.3f}{ratio}")
        prev = t

    # ── 結論 ────────────────────────────────────────
    print("\n" + "=" * 50)
    print("預期行為 (×倍數 = n 加倍時執行時間應增長倍數)：")
    print("  Array Sum   O(n)       → n×10  時間 ≈ ×10")
    print("  Merge Sort  O(n log n) → n×10  時間 ≈ ×10~11")
    print("  Insert Sort O(n²)      → n×2   時間 ≈ ×4")
    print()


if __name__ == "__main__":
    main()
