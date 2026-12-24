
NOTES = {
    "set_queue_implementations": {
        "title": "Set and Queue Implementations in Java",
        "sections": [
            {
                "heading": "1. Set Interface",
                "content": """
Set is a collection that does not allow duplicate elements.

Important characteristics:
- No duplicate elements.
- Does not support index-based access.
- Ordering depends on the implementation.

Common implementations:
1. HashSet
2. LinkedHashSet
3. TreeSet
"""
            },
            {
                "heading": "2. HashSet",
                "content": """
HashSet stores unique elements using a hash table.

Features:
- Does not guarantee iteration order.
- Allows one null element.
- Does not allow duplicates.
- Average basic add, remove and contains operations are O(1),
  assuming good hash distribution.

Example:

```java
import java.util.*;

class Main {
    public static void main(String[] args) {
        HashSet<Integer> set = new HashSet<>();

        set.add(10);
        set.add(20);
        set.add(10);
        set.add(30);

        System.out.println(set);
        System.out.println(set.contains(20));

        set.remove(10);
        System.out.println(set);
    }
}
```

Adding a duplicate does not create another element.
"""
            },
            {
                "heading": "3. LinkedHashSet",
                "content": """
LinkedHashSet is a HashSet-based implementation that maintains
insertion order during iteration.

Features:
- Does not allow duplicates.
- Maintains insertion order.
- Allows one null element.
- Usually has average O(1) basic operations.

Example:

```java
import java.util.*;

class Main {
    public static void main(String[] args) {
        LinkedHashSet<String> set = new LinkedHashSet<>();

        set.add("Java");
        set.add("Python");
        set.add("C");
        set.add("Java");

        System.out.println(set);
    }
}
```

Output:
[Java, Python, C]
"""
            },
            {
                "heading": "4. TreeSet",
                "content": """
TreeSet stores unique elements in sorted order.

Features:
- Implements the NavigableSet interface.
- Uses a tree-based structure.
- Natural ordering is used by default.
- A Comparator can define custom ordering.
- Basic add, remove and contains operations are O(log n).
- Normally does not permit null with natural ordering.

Example:

```java
import java.util.*;

class Main {
    public static void main(String[] args) {
        TreeSet<Integer> set = new TreeSet<>();

        set.add(40);
        set.add(10);
        set.add(30);
        set.add(20);

        System.out.println(set);
        System.out.println(set.first());
        System.out.println(set.last());
        System.out.println(set.higher(20));
    }
}
```

Output:
[10, 20, 30, 40]
10
40
30

Useful methods:
- first()
- last()
- higher()
- lower()
- ceiling()
- floor()
- pollFirst()
- pollLast()
"""
            },
            {
                "heading": "5. HashSet vs LinkedHashSet vs TreeSet",
                "content": """
HashSet:
- Unique elements.
- No guaranteed iteration order.
- Average O(1) basic operations.

LinkedHashSet:
- Unique elements.
- Maintains insertion order.
- Average O(1) basic operations.

TreeSet:
- Unique elements.
- Maintains sorted order.
- O(log n) basic operations.

Exam tip:
Insertion order = LinkedHashSet
Sorted order = TreeSet
No guaranteed order = HashSet
"""
            },
            {
                "heading": "6. Queue Interface",
                "content": """
Queue generally follows FIFO (First In, First Out).

Main methods:
- offer(): inserts an element.
- poll(): removes and returns the head, or null if empty.
- peek(): returns the head without removing it, or null if empty.
- remove(): removes the head; throws an exception if empty.
- element(): returns the head; throws an exception if empty.

Example:

```java
import java.util.*;

class Main {
    public static void main(String[] args) {
        Queue<Integer> q = new LinkedList<>();

        q.offer(10);
        q.offer(20);
        q.offer(30);

        System.out.println(q.peek());
        System.out.println(q.poll());
        System.out.println(q);
    }
}
```

Output:
10
10
[20, 30]
"""
            },
            {
                "heading": "7. PriorityQueue",
                "content": """
PriorityQueue processes elements according to priority rather than
simple insertion order.

Features:
- Implements Queue.
- Uses a priority heap.
- By default, the smallest element has the highest priority.
- Does not guarantee sorted iteration order.
- Does not permit null elements.
- offer() and poll() are O(log n); peek() is O(1).

Example:

```java
import java.util.*;

class Main {
    public static void main(String[] args) {
        PriorityQueue<Integer> pq = new PriorityQueue<>();

        pq.offer(30);
        pq.offer(10);
        pq.offer(20);

        while (!pq.isEmpty()) {
            System.out.println(pq.poll());
        }
    }
}
```

Output:
10
20
30

For reverse priority:

```java
PriorityQueue<Integer> pq =
    new PriorityQueue<>(Comparator.reverseOrder());
```
"""
            },
            {
                "heading": "8. ArrayDeque",
                "content": """
ArrayDeque is a resizable-array implementation of the Deque interface.

Deque means Double Ended Queue.

Features:
- Insertion and removal at both ends.
- Can be used as a queue or stack.
- Does not permit null elements.
- Not synchronized.
- Usually preferred over legacy Stack for stack operations.

Example:

```java
import java.util.*;

class Main {
    public static void main(String[] args) {
        ArrayDeque<Integer> deque = new ArrayDeque<>();

        deque.addFirst(10);
        deque.addLast(20);
        deque.addFirst(5);

        System.out.println(deque);

        deque.removeFirst();
        deque.removeLast();

        System.out.println(deque);
    }
}
```

Stack-style methods:
- push()
- pop()
- peek()

Queue-style methods:
- offer()
- poll()
- peek()
"""
            },
            {
                "heading": "9. Important Exam Points",
                "content": """
- Set does not allow duplicate elements.
- HashSet does not guarantee iteration order.
- LinkedHashSet maintains insertion order.
- TreeSet stores elements in sorted order.
- Queue generally follows FIFO.
- PriorityQueue uses priority-based processing.
- ArrayDeque supports insertion and deletion at both ends.
- PriorityQueue iteration is not guaranteed to be sorted.
- ArrayDeque does not allow null elements.
"""
            }
        ],
        "related": [
            ("Collections Framework", "collections_framework"),
            ("Generics", "generics"),
            ("Bounded Types and Wildcards", "bounded_types_wildcards")
        ]
    }
}
