
NOTES = {
    "latches_and_barriers": {
        "title": "CountDownLatch and CyclicBarrier",
        "content": r"""
# CountDownLatch and CyclicBarrier

## 1. Introduction

Java provides synchronization utilities that help coordinate multiple threads.

Two important classes are:

- CountDownLatch
- CyclicBarrier

Both belong to `java.util.concurrent`.

## 2. CountDownLatch

A CountDownLatch allows one or more threads to wait until a specified number of operations are completed.

It maintains a counter.

Working:

1. Create a latch with an initial count.
2. Worker threads perform their tasks.
3. Each completed task calls `countDown()`.
4. Waiting threads continue when the count reaches zero.

Example:

```java
import java.util.concurrent.CountDownLatch;

public class LatchDemo {
    public static void main(String[] args)
            throws InterruptedException {

        CountDownLatch latch = new CountDownLatch(3);

        for (int i = 1; i <= 3; i++) {
            final int id = i;

            new Thread(() -> {
                System.out.println("Task " + id + " completed");
                latch.countDown();
            }).start();
        }

        latch.await();

        System.out.println("All tasks completed");
    }
}
```

Output order of task messages may vary, but the final message appears after all three countdowns.

## 3. Important CountDownLatch Methods

| Method | Purpose |
|---|---|
| countDown() | Decreases the count by one |
| await() | Waits until count reaches zero |
| getCount() | Returns current count |

A CountDownLatch is one-time use. Once its count reaches zero, it cannot be reset.

## 4. CyclicBarrier

A CyclicBarrier allows a fixed number of threads to wait for one another at a common barrier point.

When all required threads reach the barrier, they can proceed.

Example:

```java
import java.util.concurrent.CyclicBarrier;

public class BarrierDemo {
    public static void main(String[] args) {
        CyclicBarrier barrier = new CyclicBarrier(
            3,
            () -> System.out.println("All threads reached barrier")
        );

        for (int i = 1; i <= 3; i++) {
            final int id = i;

            new Thread(() -> {
                try {
                    System.out.println("Thread " + id + " arrived");

                    barrier.await();

                    System.out.println("Thread " + id + " continued");

                } catch (Exception e) {
                    System.out.println(e.getMessage());
                }
            }).start();
        }
    }
}
```

## 5. Important CyclicBarrier Methods

| Method | Purpose |
|---|---|
| await() | Waits until all parties reach the barrier |
| getParties() | Returns the number of parties |
| getNumberWaiting() | Returns number of currently waiting threads |
| reset() | Resets the barrier |

A CyclicBarrier can be reused after the waiting parties are released.

## 6. CountDownLatch vs CyclicBarrier

| CountDownLatch | CyclicBarrier |
|---|---|
| One-time synchronization | Reusable synchronization |
| Counter decreases to zero | Threads meet at a common barrier |
| One or more threads can wait | Participating threads wait for one another |
| No barrier action | Can execute a barrier action |
| Cannot be reset | Can be reset |

## 7. Real-Life Examples

CountDownLatch:
- Wait until three services finish starting.
- Wait until all files are processed.
- Wait for multiple tasks before generating a report.

CyclicBarrier:
- Coordinate multiple simulation workers at the end of each round.
- Wait until all parallel computations finish a phase.
- Synchronize threads in repeated processing phases.

## 8. Important Exam Points

- Both classes belong to `java.util.concurrent`.
- CountDownLatch uses `countDown()` and `await()`.
- CountDownLatch cannot be reset.
- CyclicBarrier uses `await()`.
- CyclicBarrier is reusable.
- CyclicBarrier can have a barrier action.
- CountDownLatch is suitable for waiting for a set of events.
"""
        ,
        "related": (
            ("Multithreading", "multithreading"),
            ("Inter-Thread Communication", "inter_thread_communication"),
            ("Concurrency Utilities", "concurrency_utilities"),
            ("Locks and Conditions", "locks_and_conditions"),
        ),
    }
}
