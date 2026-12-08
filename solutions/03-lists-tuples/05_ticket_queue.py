# Exercise 03.5: a ticket queue (solution)

from collections import deque

queue = []
queue.append("T-101")
queue.append("T-102")
queue.append("T-103")
print("Queue:", queue)

taken = queue.pop(0)
print("Agent takes", taken, "| queue:", queue)

queue.append("T-104")
queue.insert(0, "T-999")
print("Urgent added | queue:", queue)

print("Agent takes", queue.pop(0))
print("Agent takes", queue.pop(0))
print(len(queue), "waiting:", queue)

# Stretch: deque is designed for adding and removing at both ends
q = deque(["T-101", "T-102", "T-103"])
q.appendleft("T-999")
print("deque takes", q.popleft(), "| left:", list(q))
