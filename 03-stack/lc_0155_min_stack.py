"""LC 155 — Min Stack (https://leetcode.com/problems/min-stack/)

Approach: Pair stack storing (value, min_so_far) at every depth.
Time:  O(1) for push, pop, top, getMin
Space: O(n) auxiliary space
"""


class MinStack:
    def __init__(self):
        self.stack: list[tuple[int, int]] = []

    def push(self, val: int) -> None:
        if not self.stack:
            self.stack.append((val, val))
        else:
            current_min = self.stack[-1][1]
            self.stack.append((val, min(val, current_min)))

    def pop(self) -> None:
        self.stack.pop()

    def top(self) -> int:
        return self.stack[-1][0]

    def getMin(self) -> int:
        return self.stack[-1][1]


def _run_tests() -> None:
    # Standard example
    ms = MinStack()
    ms.push(-2)
    ms.push(0)
    ms.push(-3)
    assert ms.getMin() == -3
    ms.pop()
    assert ms.top() == 0
    assert ms.getMin() == -2

    # Duplicate minimum trap check
    ms2 = MinStack()
    ms2.push(2)
    ms2.push(0)
    ms2.push(0)
    assert ms2.getMin() == 0
    ms2.pop()
    assert ms2.getMin() == 0
    ms2.pop()
    assert ms2.getMin() == 2

    # Single element
    ms3 = MinStack()
    ms3.push(42)
    assert ms3.top() == 42
    assert ms3.getMin() == 42

    print("All LC 155 tests passed!")


if __name__ == "__main__":
    _run_tests()
