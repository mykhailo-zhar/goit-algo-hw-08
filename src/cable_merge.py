import heapq
import random
from collections import deque


def naive_merge_cables(cables: list):
    """
    Minimized cable length naively assuming that merged cable should be pushed to the front.

    Does not achieve optimum

    Args:
        cables (list): Cables to merge

    Returns:
        list: Cummulative merge price list
    """
    stacked_cables = deque(sorted(cables))
    merge_history = []
    while len(stacked_cables) > 1:
        cable_1, cable_2 = stacked_cables.popleft(), stacked_cables.popleft()
        new_cable = cable_1 + cable_2
        print(f"Combining: {cable_1} and {cable_2} -> {new_cable}")
        stacked_cables.appendleft(new_cable)
        merge_history.append(new_cable)
        print(f"Left over cables: {stacked_cables}")
    return merge_history


def naive_merge_cables_suboptimal(cables: list):
    """
    Minimizes cable length without using heap. Suboptimal

    Iteration over cables - O(N)
    Sorting cables on every iteration - O(N log N)
    Combined - O(N * N log N) -> O(N^2)


    Args:
        cables (list): Cables to merge

    Returns:
        list: Cummulative merge price list
    """
    stacked_cables = sorted(cables)
    merge_history = []
    while len(stacked_cables) > 1:
        cable_1, cable_2 = stacked_cables.pop(0), stacked_cables.pop(0)
        new_cable = cable_1 + cable_2
        print(f"Combining: {cable_1} and {cable_2} -> {new_cable}")
        stacked_cables.append(new_cable)
        stacked_cables.sort()

        merge_history.append(new_cable)
        print(f"Left over cables: {stacked_cables}")
    return merge_history


def merge_cables(cables: list):
    """
    Minimizes cable size by using heap. Optimal

    Heap construction - O(N)
    Iteration over cables - O(N)
    Heap reconstruction during pops - 2 * O(log N)
    Heap reconstruction during insertions - O(log N)
    Overall - O(N) + O(N * (3 * log(N))) = O (N * log N)


    Args:
        cables (list): Cables to merge

    Returns:
        list: Cummulative merge price list
    """
    heap = [cable for cable in cables]
    heapq.heapify(heap)
    merge_history = []
    while len(heap) > 1:
        cable_1, cable_2 = heapq.heappop(heap), heapq.heappop(heap)
        new_cable = cable_1 + cable_2
        print(f"Combining: {cable_1} and {cable_2} -> {new_cable}")
        heapq.heappush(heap, new_cable)
        merge_history.append(new_cable)
        print(f"Left over cables: {heap}")
    return merge_history


def main():
    cables = random.sample([i for i in range(100)], 5)

    print(f"\n\nCables: {sorted(cables)}")
    print("Naive merging: \n\n")
    naive_merge_history = naive_merge_cables(cables)
    print(f"Naive cable merge history: {naive_merge_history}")
    print(f"Naive minimum sum {sum(naive_merge_history)}")

    print(f"\n\nCables: {sorted(cables)}")
    print("Suboptimal merging: \n\n")
    suboptimal_merge_history = naive_merge_cables_suboptimal(cables)
    print(f"Suboptimal cable merge history: {suboptimal_merge_history}")
    print(f"Suboptimal minimum sum {sum(suboptimal_merge_history)}")

    print(f"\n\nCables: {sorted(cables)}")
    print("Optimal merging: \n\n")
    merge_history = merge_cables(cables)
    print(f"Optimal cable merge history: {merge_history}")
    print(f"Optimal minimum sum {sum(merge_history)}")


if __name__ == "__main__":
    main()
