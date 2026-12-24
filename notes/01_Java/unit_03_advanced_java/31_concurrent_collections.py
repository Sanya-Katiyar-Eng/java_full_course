
NOTES = {
    "concurrent_collections": {
        "title": "Concurrent Collections",
        "content": r"""
# Concurrent Collections in Java

## 1. Introduction

Concurrent collections are thread-safe collection classes designed for use by multiple threads.

They are available mainly in the `java.util.concurrent` package.

Ordinary collections such as ArrayList and HashMap are not automatically thread-safe for concurrent modification.

Concurrent collections provide suitable mechanisms for shared access.

## 2. Important Concurrent Collections

| Collection | Purpose |
|---|---|
| ConcurrentHashMap | Concurrent key-value storage |
| CopyOnWriteArrayList | Thread-safe list using copy-on-write |
| CopyOnWriteArraySet | Thread-safe set using copy-on-write |
| BlockingQueue | Queue supporting blocking operations |
| ConcurrentLinkedQueue | Non-blocking concurrent queue |
| ConcurrentSkipListMap | Concurrent sorted map |
| ConcurrentSkipListSet | Concurrent sorted set |

## 3. ConcurrentHashMap

`ConcurrentHashMap` is a thread-safe implementation of a map.

Multiple threads can access and update it concurrently.

Example:

```java
import java.util.concurrent.ConcurrentHashMap;

public class ConcurrentMapDemo {
    public static void main(String[] args) {
        ConcurrentHashMap<Integer, String> map =
            new ConcurrentHashMap<>();

        map.put(1, "Java");
        map.put(2, "Python");

        System.out.println(map.get(1));

        map.putIfAbsent(3, "C++");

        System.out.println(map);
    }
}
```

Important points:

- It does not allow null keys.
- It does not allow null values.
- It supports concurrent access.
- It provides atomic methods such as `putIfAbsent()` and `compute()`.

## 4. CopyOnWriteArrayList

`CopyOnWriteArrayList` is a thread-safe list.

For modifying operations, it creates a new copy of its underlying array.

It is useful when:
- Read operations are frequent.
- Write operations are relatively rare.
- Iteration should not be affected by concurrent modifications.

Example:

```java
import java.util.concurrent.CopyOnWriteArrayList;

public class CopyOnWriteDemo {
    public static void main(String[] args) {
        CopyOnWriteArrayList<String> list =
            new CopyOnWriteArrayList<>();

        list.add("Java");
        list.add("Python");
        list.add("C++");

        for (String item : list) {
            System.out.println(item);
        }
    }
}
```

Its iterators work on a snapshot of the list at the time the iterator was created.

## 5. BlockingQueue

A BlockingQueue is a queue that supports operations which can wait when necessary.

Examples:

- `put()` waits if the queue is full.
- `take()` waits if the queue is empty.

Common implementations:

- ArrayBlockingQueue
- LinkedBlockingQueue
- PriorityBlockingQueue
- DelayQueue
- SynchronousQueue

Example:

```java
import java.util.concurrent.*;

public class BlockingQueueDemo {
    public static void main(String[] args)
            throws InterruptedException {

        BlockingQueue<Integer> queue =
            new ArrayBlockingQueue<>(2);

        queue.put(10);
        queue.put(20);

        System.out.println(queue.take());
        System.out.println(queue.take());
    }
}
```

Output:

```text
10
20
```

## 6. Producer-Consumer Using BlockingQueue

BlockingQueue simplifies producer-consumer communication.

```java
import java.util.concurrent.*;

public class ProducerConsumerDemo {
    public static void main(String[] args) {
        BlockingQueue<Integer> queue =
            new ArrayBlockingQueue<>(5);

        Thread producer = new Thread(() -> {
            try {
                queue.put(100);
                System.out.println("Produced: 100");
            } catch (InterruptedException e) {
                Thread.currentThread().interrupt();
            }
        });

        Thread consumer = new Thread(() -> {
            try {
                int value = queue.take();
                System.out.println("Consumed: " + value);
            } catch (InterruptedException e) {
                Thread.currentThread().interrupt();
            }
        });

        producer.start();
        consumer.start();
    }
}
```

## 7. ConcurrentLinkedQueue

`ConcurrentLinkedQueue` is a thread-safe, non-blocking queue.

It is useful when multiple threads need to add and remove elements without waiting for the queue to become available.

It is unbounded in its standard implementation.

Unlike BlockingQueue, it does not provide blocking `put()` and `take()` operations.

## 8. ConcurrentSkipListMap

`ConcurrentSkipListMap` is a concurrent sorted map.

Features:

- Stores key-value pairs.
- Maintains keys in sorted order.
- Supports concurrent access.
- Does not allow null keys or values.

Example:

```java
import java.util.concurrent.ConcurrentSkipListMap;

public class SortedMapDemo {
    public static void main(String[] args) {
        ConcurrentSkipListMap<Integer, String> map =
            new ConcurrentSkipListMap<>();

        map.put(3, "C");
        map.put(1, "A");
        map.put(2, "B");

        System.out.println(map);
    }
}
```

The keys are displayed in sorted order.

## 9. Ordinary vs Concurrent Collections

| Ordinary Collection | Concurrent Alternative |
|---|---|
| HashMap | ConcurrentHashMap |
| ArrayList | CopyOnWriteArrayList |
| HashSet | CopyOnWriteArraySet |
| TreeMap | ConcurrentSkipListMap |
| Queue | BlockingQueue or ConcurrentLinkedQueue |

These alternatives are not always direct replacements. Choose according to the required ordering, blocking and performance behaviour.

## 10. Important Exam Points

- Concurrent collections support safe concurrent access.
- ConcurrentHashMap does not allow null keys or values.
- CopyOnWriteArrayList copies its underlying array on modification.
- CopyOnWriteArrayList iterators use snapshots.
- BlockingQueue supports blocking operations.
- `put()` waits when a bounded queue is full.
- `take()` waits when a queue is empty.
- ConcurrentLinkedQueue is non-blocking.
- ConcurrentSkipListMap maintains sorted keys.
- Concurrent collections are available in `java.util.concurrent`.
"""
        ,
        "related": (
            ("Collections Framework", "collections_framework"),
            ("Map Implementations", "map_implementations"),
            ("List Implementations", "list_implementations"),
            ("Set and Queue Implementations", "set_queue_implementations"),
            ("Multithreading", "multithreading"),
            ("Concurrency Utilities", "concurrency_utilities"),
        ),
    }
}
