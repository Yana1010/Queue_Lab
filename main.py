
from collections import deque


def firstUniqChar(s):
    counts = {}

    for char in s:
        counts[char] = counts.get(char, 0) + 1

    for i in range(len(s)):
        if counts[s[i]] == 1:
            return i

    return -1


class MyStack:

    def __init__(self):
        self.q1 = deque()
        self.q2 = deque()

    def push(self, x):
        self.q2.append(x)

        while self.q1:
            self.q2.append(self.q1.popleft())

        self.q1, self.q2 = self.q2, self.q1

    def pop(self):
        return self.q1.popleft()

    def top(self):
        return self.q1[0]

    def empty(self):
        return len(self.q1) == 0


class RecentCounter:

    def __init__(self):
        self.requests = deque()

    def ping(self, t):
        self.requests.append(t)

        while self.requests[0] < t - 3000:
            self.requests.popleft()

        return len(self.requests)


class MyCircularDeque:

    def __init__(self, k):
        self.data = [0] * k
        self.capacity = k
        self.front = 0
        self.size = 0

    def insertFront(self, value):
        if self.isFull():
            return False

        self.front = (self.front - 1) % self.capacity
        self.data[self.front] = value
        self.size += 1
        return True

    def insertLast(self, value):
        if self.isFull():
            return False

        index = (self.front + self.size) % self.capacity
        self.data[index] = value
        self.size += 1
        return True

    def deleteFront(self):
        if self.isEmpty():
            return False

        self.front = (self.front + 1) % self.capacity
        self.size -= 1
        return True

    def deleteLast(self):
        if self.isEmpty():
            return False

        self.size -= 1
        return True

    def getFront(self):
        if self.isEmpty():
            return -1

        return self.data[self.front]

    def getRear(self):
        if self.isEmpty():
            return -1

        index = (self.front + self.size - 1) % self.capacity
        return self.data[index]

    def isEmpty(self):
        return self.size == 0

    def isFull(self):
        return self.size == self.capacity


class MyCircularQueue:

    def __init__(self, k):
        self.data = [0] * k
        self.capacity = k
        self.front = 0
        self.size = 0

    def enQueue(self, value):
        if self.isFull():
            return False

        index = (self.front + self.size) % self.capacity
        self.data[index] = value
        self.size += 1
        return True

    def deQueue(self):
        if self.isEmpty():
            return False

        self.front = (self.front + 1) % self.capacity
        self.size -= 1
        return True

    def Front(self):
        if self.isEmpty():
            return -1

        return self.data[self.front]

    def Rear(self):
        if self.isEmpty():
            return -1

        index = (self.front + self.size - 1) % self.capacity
        return self.data[index]

    def isEmpty(self):
        return self.size == 0

    def isFull(self):
        return self.size == self.capacity


def movesToStamp(stamp, target):
    n = len(target)
    m = len(stamp)

    windows = [set() for _ in range(n - m + 1)]
    positions = [[] for _ in range(n)]
    made = [[] for _ in range(n - m + 1)]

    queue = deque()
    queued = [False] * (n - m + 1)
    erased = [False] * n
    result = []

    for i in range(n - m + 1):
        for j in range(m):
            pos = i + j

            if target[pos] == stamp[j]:
                made[i].append(pos)
            else:
                windows[i].add(pos)
                positions[pos].append(i)

        if not windows[i]:
            queue.append(i)
            queued[i] = True

    while queue:
        i = queue.popleft()
        result.append(i)

        for pos in made[i]:
            if erased[pos]:
                continue

            erased[pos] = True

            for window_index in positions[pos]:
                windows[window_index].discard(pos)

                if not windows[window_index] and not queued[window_index]:
                    queue.append(window_index)
                    queued[window_index] = True

    if not all(erased):
        return []

    return result[::-1]


def maxSlidingWindow(nums, k):
    q = deque()
    result = []

    for i in range(len(nums)):
        while q and q[0] <= i - k:
            q.popleft()

        while q and nums[q[-1]] <= nums[i]:
            q.pop()

        q.append(i)

        if i >= k - 1:
            result.append(nums[q[0]])

    return result


def constrainedSubsetSum(nums, k):
    dp = [0] * len(nums)
    q = deque()
    answer = nums[0]

    for i in range(len(nums)):
        while q and q[0] < i - k:
            q.popleft()

        if q:
            dp[i] = nums[i] + max(0, dp[q[0]])
        else:
            dp[i] = nums[i]

        while q and dp[q[-1]] <= dp[i]:
            q.pop()

        q.append(i)
        answer = max(answer, dp[i])

    return answer


def main():
    print("Завдання 1. Перший унікальний символ")
    print(firstUniqChar("leopard"))
    print(firstUniqChar("loveleopard"))
    print(firstUniqChar("aabb"))

    print("\nЗавдання 2. Стек за допомогою черг")
    stack = MyStack()
    stack.push(1)
    stack.push(2)
    print(stack.top())
    print(stack.pop())
    print(stack.empty())

    print("\nЗавдання 3. Кількість останніх викликів")
    counter = RecentCounter()
    print(counter.ping(1))
    print(counter.ping(100))
    print(counter.ping(3001))
    print(counter.ping(3002))

    print("\nЗавдання 4. Циклічна двостороння черга")
    circular_deque = MyCircularDeque(3)
    print(circular_deque.insertLast(1))
    print(circular_deque.insertLast(2))
    print(circular_deque.insertFront(3))
    print(circular_deque.insertFront(4))
    print(circular_deque.getRear())
    print(circular_deque.isFull())

    print("\nЗавдання 5. Циклічна черга")
    circular_queue = MyCircularQueue(3)
    print(circular_queue.enQueue(1))
    print(circular_queue.enQueue(2))
    print(circular_queue.enQueue(3))
    print(circular_queue.enQueue(4))
    print(circular_queue.Rear())

    print("\nЗавдання 6. Штампування послідовності")
    print(movesToStamp("abc", "ababc"))
    print(movesToStamp("abca", "aabcaca"))

    print("\nЗавдання 7. Максимум плаваючого вікна")
    print(maxSlidingWindow([1, 3, -1, -3, 5, 3, 6, 7], 3))

    print("\nЗавдання 8. Обмежена сума підпослідовності")
    print(constrainedSubsetSum([10, 2, -10, 5, 20], 2))


if __name__ == "__main__":
    main()
