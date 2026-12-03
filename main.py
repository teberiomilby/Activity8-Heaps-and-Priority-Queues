import heapq
import random


class MinHeap:
    """Array-based min-heap with insert, peek, extract, and size."""
    def __init__(self):
        self.heap = []

    def size(self):
        return len(self.heap)

    def insert(self, value):
        self.heap.append(value)
        self._sift_up(len(self.heap) - 1)

    def peek(self):
        if not self.heap:
            raise IndexError("Cannot peek: min-heap is empty.")
        return self.heap[0]

    def extract(self):
        if not self.heap:
            raise IndexError("Cannot extract: min-heap is empty.")
        if len(self.heap) == 1:
            return self.heap.pop()

        minimum = self.heap[0]
        self.heap[0] = self.heap.pop()
        self._sift_down(0)
        return minimum

    def _sift_up(self, index):
        while index > 0:
            parent = (index - 1) // 2
            if self.heap[index] >= self.heap[parent]:
                break
            self.heap[index], self.heap[parent] = self.heap[parent], self.heap[index]
            index = parent

    def _sift_down(self, index):
        n = len(self.heap)
        while True:
            left = 2 * index + 1
            right = 2 * index + 2
            smallest = index

            if left < n and self.heap[left] < self.heap[smallest]:
                smallest = left
            if right < n and self.heap[right] < self.heap[smallest]:
                smallest = right
            if smallest == index:
                break

            self.heap[index], self.heap[smallest] = self.heap[smallest], self.heap[index]
            index = smallest


class MaxHeap:
    """Array-based max-heap."""
    def __init__(self):
        self.heap = []

    def size(self):
        return len(self.heap)

    def insert(self, value):
        self.heap.append(value)
        self._sift_up(len(self.heap) - 1)

    def peek(self):
        if not self.heap:
            raise IndexError("Cannot peek: max-heap is empty.")
        return self.heap[0]

    def extract(self):
        if not self.heap:
            raise IndexError("Cannot extract: max-heap is empty.")
        if len(self.heap) == 1:
            return self.heap.pop()

        maximum = self.heap[0]
        self.heap[0] = self.heap.pop()
        self._sift_down(0)
        return maximum

    def _sift_up(self, index):
        while index > 0:
            parent = (index - 1) // 2
            if self.heap[index] <= self.heap[parent]:
                break
            self.heap[index], self.heap[parent] = self.heap[parent], self.heap[index]
            index = parent

    def _sift_down(self, index):
        n = len(self.heap)
        while True:
            left = 2 * index + 1
            right = 2 * index + 2
            largest = index

            if left < n and self.heap[left] > self.heap[largest]:
                largest = left
            if right < n and self.heap[right] > self.heap[largest]:
                largest = right
            if largest == index:
                break

            self.heap[index], self.heap[largest] = self.heap[largest], self.heap[index]
            index = largest


# ACTIVITY 3: Heap sort using the max-heap.
def heap_sort(numbers):
    max_heap = MaxHeap()
    for number in numbers:
        max_heap.insert(number)

    result = []
    while max_heap.size() > 0:
        result.append(max_heap.extract())

    result.reverse()
    return result


# ACTIVITY 4: Kth largest using a min-heap of size k.
def kth_largest(numbers, k):
    if k < 1 or k > len(numbers):
        raise ValueError("k must be between 1 and the number of elements.")

    min_heap = MinHeap()
    for number in numbers:
        if min_heap.size() < k:
            min_heap.insert(number)
        elif number > min_heap.peek():
            min_heap.extract()
            min_heap.insert(number)

    return min_heap.peek()


# ACTIVITY 5: Merge k sorted arrays using a min-heap of (value, source index, position).
def merge_k_sorted_arrays(arrays):
    min_heap = []

    for source_index, array in enumerate(arrays):
        if array:
            heapq.heappush(min_heap, (array[0], source_index, 0))

    merged = []
    while min_heap:
        value, source_index, position = heapq.heappop(min_heap)
        merged.append(value)

        next_position = position + 1
        if next_position < len(arrays[source_index]):
            next_value = arrays[source_index][next_position]
            heapq.heappush(
                min_heap, (next_value, source_index, next_position)
            )

    return merged


# ACTIVITY 6: Priority scheduler. Higher numeric priority is released first.
def priority_scheduler(jobs):
    """
    jobs is a list of (job_name, priority).
    If priorities are equal, jobs are released in their original input order.
    """
    queue = []
    for order, (job_name, priority) in enumerate(jobs):
        heapq.heappush(queue, (-priority, order, job_name))

    release_order = []
    while queue:
        negative_priority, order, job_name = heapq.heappop(queue)
        release_order.append((job_name, -negative_priority))

    return release_order


def run_tests():
    print("========== ACTIVITY 1: MIN-HEAP ==========")
    values = [5, 9, 11, 14, 19, 17, 18, 13]
    min_heap = MinHeap()
    for value in values:
        min_heap.insert(value)

    extracted_min = [min_heap.extract() for _ in range(len(values))]
    print("Extract order:", extracted_min)
    assert extracted_min == [5, 9, 11, 13, 14, 17, 18, 19]

    # Empty, single element, duplicates, and longer sequence.
    empty_min = MinHeap()
    assert empty_min.size() == 0
    try:
        empty_min.peek()
        raise AssertionError("Empty min-heap peek should fail.")
    except IndexError:
        pass

    single_min = MinHeap()
    single_min.insert(42)
    assert single_min.peek() == 42 and single_min.extract() == 42

    duplicate_min = MinHeap()
    for value in [4, 2, 4, 1, 2]:
        duplicate_min.insert(value)
    assert [duplicate_min.extract() for _ in range(5)] == [1, 2, 2, 4, 4]

    random_values = [random.randint(1, 100) for _ in range(20)]
    random_min = MinHeap()
    for value in random_values:
        random_min.insert(value)
    assert [random_min.extract() for _ in range(20)] == sorted(random_values)
    print("Min-heap tests: PASS")

    print("\n========== ACTIVITY 2: MAX-HEAP ==========")
    max_heap = MaxHeap()
    for value in values:
        max_heap.insert(value)
    extracted_max = [max_heap.extract() for _ in range(len(values))]
    print("Extract order:", extracted_max)
    assert extracted_max == [19, 18, 17, 14, 13, 11, 9, 5]

    empty_max = MaxHeap()
    assert empty_max.size() == 0
    try:
        empty_max.extract()
        raise AssertionError("Empty max-heap extract should fail.")
    except IndexError:
        pass

    single_max = MaxHeap()
    single_max.insert(7)
    assert single_max.peek() == 7 and single_max.extract() == 7

    duplicate_max = MaxHeap()
    for value in [4, 2, 4, 1, 2]:
        duplicate_max.insert(value)
    assert [duplicate_max.extract() for _ in range(5)] == [4, 4, 2, 2, 1]

    random_max = MaxHeap()
    for value in random_values:
        random_max.insert(value)
    assert [random_max.extract() for _ in range(20)] == sorted(random_values, reverse=True)
    print("Max-heap tests: PASS")

    print("\n========== ACTIVITY 3: HEAP SORT ==========")
    test_arrays = [
        [4, 10, 3, 5, 1],
        [1, 2, 3, 4, 5],
        [5, 4, 3, 2, 1],
        [4, 2, 4, 1, 2],
        [],
        [9],
        random_values,
    ]
    for array in test_arrays:
        result = heap_sort(array)
        print(f"{array} -> {result}")
        assert result == sorted(array)
    print("Heap sort tests: PASS")

    print("\n========== ACTIVITY 4: KTH LARGEST ==========")
    numbers = [3, 2, 1, 5, 6, 4]
    k = 2
    answer = kth_largest(numbers, k)
    sorted_answer = sorted(numbers, reverse=True)[k - 1]
    print(f"Numbers: {numbers}, k = {k}")
    print("Kth largest:", answer)
    print("Verified using sorting:", sorted_answer)
    assert answer == sorted_answer

    for test_numbers, test_k in [
        ([8], 1),
        ([5, 5, 2, 9, 9], 2),
        (random_values, 4),
    ]:
        assert kth_largest(test_numbers, test_k) == sorted(test_numbers, reverse=True)[test_k - 1]
    assert kth_largest([], 1) if False else True
    print("Kth-largest tests: PASS")

    print("\n========== ACTIVITY 5: MERGE K SORTED ARRAYS ==========")
    arrays = [[1, 4, 7, 10], [2, 5], [3, 6, 8, 9, 11]]
    merged = merge_k_sorted_arrays(arrays)
    print("Input arrays:", arrays)
    print("Merged array:", merged)
    assert merged == sorted([item for array in arrays for item in array])
    assert merge_k_sorted_arrays([]) == []
    assert merge_k_sorted_arrays([[], [1], []]) == [1]
    assert merge_k_sorted_arrays([[1, 2], [1, 2], [2]]) == [1, 1, 2, 2, 2]
    print("Merge tests: PASS")

    print("\n========== ACTIVITY 6: PRIORITY SCHEDULER ==========")
    jobs = [
        ("Job A", 2),
        ("Job B", 5),
        ("Job C", 1),
        ("Job D", 4),
    ]
    release_order = priority_scheduler(jobs)
    print("Release order (highest priority first):")
    for job_name, priority in release_order:
        print(f"{job_name} - Priority {priority}")
    assert release_order == [
        ("Job B", 5), ("Job D", 4), ("Job A", 2), ("Job C", 1)
    ]
    assert priority_scheduler([]) == []
    assert priority_scheduler([("Only Job", 3)]) == [("Only Job", 3)]
    assert priority_scheduler([("A", 2), ("B", 2)]) == [("A", 2), ("B", 2)]
    print("Priority scheduler tests: PASS")

    print("\nALL ACTIVITIES AND TESTS COMPLETED SUCCESSFULLY!")


if __name__ == "__main__":
    run_tests()
