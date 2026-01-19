#!/usr/bin/env python3
"""Python containers usage demo

Run this script to see examples of common container types and operations.
"""

from collections import deque, namedtuple, defaultdict, Counter, OrderedDict, ChainMap
from array import array
import heapq


def list_demo():
	lst = [1, 2, 3]
	lst.append(4)
	lst.extend([5, 6])
	print("List:", lst)
	print("List comprehension:", [x * x for x in lst if x % 2 == 0])


def tuple_demo():
	t = (1, 2, 3)
	a, b, c = t
	print("Tuple:", t, "unpack:", a, b, c)


def set_demo():
	s = {1, 2, 3, 2}
	s.add(4)
	print("Set:", s)
	print("Union:", s | {3, 5})


def dict_demo():
	d = {"a": 1, "b": 2}
	d["c"] = 3
	print("Dict:", d)
	print("Keys:", list(d.keys()))


def deque_demo():
	dq = deque([1, 2, 3])
	dq.appendleft(0)
	dq.append(4)
	dq.popleft()
	print("Deque:", dq)


def namedtuple_demo():
	Point = namedtuple("Point", "x y")
	p = Point(2, 3)
	print("NamedTuple:", p, "x:", p.x)


def defaultdict_demo():
	dd = defaultdict(list)
	dd["a"].append(1)
	print("DefaultDict:", dict(dd))


def counter_demo():
	c = Counter("abracadabra")
	print("Counter most common:", c.most_common(3))


def ordereddict_demo():
	od = OrderedDict()
	od["a"] = 1
	od["b"] = 2
	od.move_to_end("a")
	print("OrderedDict:", od)


def chainmap_demo():
	a = {"x": 1}
	b = {"y": 2}
	cm = ChainMap(a, b)
	print("ChainMap get x,y:", cm["x"], cm["y"])


def heap_demo():
	nums = [5, 1, 3, 2]
	heapq.heapify(nums)
	heapq.heappush(nums, 0)
	smallest = heapq.heappop(nums)
	print("Heap smallest:", smallest)


def array_demo():
	arr = array("i", [1, 2, 3])
	arr.append(4)
	print("Array:", arr.tolist())


def bytes_demo():
	b = bytearray(b"hello")
	mv = memoryview(b)
	mv[0] = ord("H")
	print("Bytearray/memoryview:", b)


def main():
	print("Python containers demo\n")
	list_demo()
	tuple_demo()
	set_demo()
	dict_demo()
	deque_demo()
	namedtuple_demo()
	defaultdict_demo()
	counter_demo()
	ordereddict_demo()
	chainmap_demo()
	heap_demo()
	array_demo()
	bytes_demo()
	print("\nDemo completed.")


if __name__ == "__main__":
	main()