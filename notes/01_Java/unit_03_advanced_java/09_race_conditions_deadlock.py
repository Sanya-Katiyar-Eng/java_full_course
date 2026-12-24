
NOTES = {
    "race_conditions_deadlock": {
        "title": "Race Conditions and Deadlock in Java",
        "unit": "Unit III - Advanced Java",
        "sections": [
            {
                "heading": "1. Race Condition",
                "body": '''
A race condition occurs when multiple threads access shared data concurrently and the final result depends on their unpredictable execution order.

**Example:**

Two threads execute `count++` on the same shared variable.

The increment operation is not atomic. It involves reading, modifying and writing.

Both threads may read the same old value and overwrite each other's updates.

**Result:** Lost updates and incorrect output.

**Prevention:**
- synchronized methods
- synchronized blocks
- Atomic classes
- Appropriate concurrent utilities
'''
            },
            {
                "heading": "2. Deadlock",
                "body": '''
Deadlock is a situation in which two or more threads wait indefinitely for resources held by each other.

**Example:**

- Thread 1 holds Lock A and waits for Lock B.
- Thread 2 holds Lock B and waits for Lock A.
- Neither thread can proceed.

**Conceptual diagram:**

```text id="g5mxj7"
Thread 1              Thread 2
   |                     |
 Holds Lock A         Holds Lock B
   |                     |
 Waits for B          Waits for A
   |                     |
   +------ DEADLOCK -----+
```
'''
            },
            {
                "heading": "3. Four Necessary Conditions of Deadlock",
                "body": '''
Deadlock requires all four Coffman conditions to hold simultaneously.

1. **Mutual Exclusion:** At least one resource can be used by only one thread at a time.
2. **Hold and Wait:** A thread holds one resource while waiting for another.
3. **No Preemption:** Resources cannot be forcibly taken away; they must be released voluntarily.
4. **Circular Wait:** A circular chain of threads exists, where each waits for a resource held by the next.

**Exam point:** Breaking any one of these four conditions can prevent deadlock.
'''
            },
            {
                "heading": "4. Deadlock Example",
                "body": '''
Two threads acquire locks in opposite order.

```java id="7bsqf2"
Object lockA = new Object();
Object lockB = new Object();

// Thread 1:
synchronized (lockA) {
    synchronized (lockB) {
        // work
    }
}

// Thread 2:
synchronized (lockB) {
    synchronized (lockA) {
        // work
    }
}
```

If each thread acquires its first lock before the other acquires its second lock, they can deadlock.
'''
            },
            {
                "heading": "5. Prevention of Deadlock",
                "body": '''
Common techniques:

1. Always acquire locks in a consistent global order.
2. Avoid unnecessary nested locks.
3. Keep synchronized sections short.
4. Use timed lock acquisition with `ReentrantLock.tryLock()`.
5. Design resource allocation carefully.

**Important:** Java does not automatically resolve every application-level deadlock.
'''
            },
            {
                "heading": "6. Starvation",
                "body": '''
Starvation occurs when a thread waits for a very long time or indefinitely because other threads repeatedly obtain the resources or CPU time it needs.

It can occur due to unfair scheduling or lock acquisition.

**Difference from deadlock:**
- Deadlock: Threads are blocked waiting for each other.
- Starvation: A thread is repeatedly denied the resources or execution opportunity it needs.
'''
            },
            {
                "heading": "7. Livelock",
                "body": '''
Livelock occurs when threads remain active and repeatedly respond to each other's actions, but make no useful progress.

**Difference:**
- Deadlock: Threads are blocked.
- Livelock: Threads are active but unable to progress.
- Starvation: One or more threads do not get sufficient access to resources.
'''
            }
        ],
        "code": '''import java.util.concurrent.atomic.AtomicInteger;

public class Main {

    public static void main(String[] args)
            throws InterruptedException {

        AtomicInteger count = new AtomicInteger(0);

        Runnable task = () -> {
            for (int i = 0; i < 1000; i++) {
                count.incrementAndGet();
            }
        };

        Thread t1 = new Thread(task);
        Thread t2 = new Thread(task);

        t1.start();
        t2.start();

        t1.join();
        t2.join();

        System.out.println(count.get());
    }
}''',
        "output": '''2000''',
        "related": [
            ("Synchronization", "synchronization"),
            ("Inter-Thread Communication", "inter_thread_communication"),
            ("Multithreading", "multithreading")
        ],
        "exam_points": [
            "Race condition depends on unpredictable thread execution order.",
            "count++ is not an atomic operation.",
            "Deadlock involves indefinite waiting for resources.",
            "Deadlock has four necessary Coffman conditions.",
            "Mutual exclusion, hold and wait, no preemption and circular wait are the four conditions.",
            "Consistent lock ordering helps prevent deadlock.",
            "Starvation means a thread does not get sufficient resources or execution opportunity.",
            "Livelock means threads remain active but make no progress.",
            "AtomicInteger provides atomic integer operations.",
            "Deadlock, starvation and livelock are different problems."
        ]
    }
}
