
NOTES = {
    "semaphores": {
        "title": "Semaphore in Java",
        "content": r"""
# Semaphore in Java

## 1. Introduction

A Semaphore is a synchronization mechanism that controls access to a shared resource using permits.

It belongs to the `java.util.concurrent` package.

A semaphore maintains a count of available permits.

- A thread acquires a permit before accessing a resource.
- A thread releases the permit after completing its work.
- If no permit is available, the acquiring thread waits.

## 2. Types of Semaphore

### Binary Semaphore

A semaphore initialized with one permit is commonly used to allow one thread at a time.

### Counting Semaphore

A semaphore initialized with multiple permits allows a limited number of threads to access a resource simultaneously.

## 3. Creating a Semaphore

```java
import java.util.concurrent.Semaphore;

Semaphore semaphore = new Semaphore(3);
```

This creates a semaphore with three permits.

## 4. Important Methods

| Method | Purpose |
|---|---|
| acquire() | Acquires a permit; waits if none is available |
| release() | Releases a permit |
| availablePermits() | Returns available permit count |
| tryAcquire() | Attempts to acquire without waiting indefinitely |
| acquire(int n) | Acquires multiple permits |
| release(int n) | Releases multiple permits |

## 5. Example

```java
import java.util.concurrent.Semaphore;

class SharedResource {
    private final Semaphore semaphore =
        new Semaphore(2);

    void useResource(int id) {
        try {
            semaphore.acquire();

            System.out.println(
                "Thread " + id + " is using resource"
            );

            Thread.sleep(1000);

        } catch (InterruptedException e) {
            Thread.currentThread().interrupt();

        } finally {
            // Release only if a permit was acquired.
        }
    }
}

public class SemaphoreDemo {
    public static void main(String[] args) {
        Semaphore semaphore = new Semaphore(2);

        for (int i = 1; i <= 5; i++) {
            final int id = i;

            new Thread(() -> {
                boolean acquired = false;

                try {
                    semaphore.acquire();
                    acquired = true;

                    System.out.println(
                        "Thread " + id + " entered"
                    );

                    Thread.sleep(1000);

                } catch (InterruptedException e) {
                    Thread.currentThread().interrupt();

                } finally {
                    if (acquired) {
                        semaphore.release();
                    }
                }
            }).start();
        }
    }
}
```

At most two threads can hold permits simultaneously.

## 6. Fair Semaphore

A fair semaphore grants permits approximately in FIFO waiting order.

```java
Semaphore semaphore = new Semaphore(3, true);
```

The second argument `true` enables fairness.

A fair semaphore can reduce the chance of indefinite postponement, although scheduling and execution order are not guaranteed.

## 7. Semaphore vs Lock

| Semaphore | Lock |
|---|---|
| Controls access using permits | Provides exclusive or shared locking mechanisms |
| Can allow multiple permit holders | ReentrantLock provides exclusive ownership |
| A permit may be released by a different thread | A ReentrantLock must be unlocked by its owning thread |
| Useful for limiting concurrent access | Useful for protecting critical sections |

## 8. Important Exam Points

- Semaphore belongs to `java.util.concurrent`.
- It controls access through permits.
- `acquire()` obtains a permit.
- `release()` returns a permit.
- A counting semaphore can allow multiple threads.
- A binary semaphore commonly uses one permit.
- A fair semaphore can use FIFO ordering.
- Always handle interruption and release acquired permits correctly.
"""
        ,
        "related": (
            ("Multithreading", "multithreading"),
            ("Synchronization", "synchronization"),
            ("Locks and Conditions", "locks_and_conditions"),
            ("Concurrency Utilities", "concurrency_utilities"),
        ),
    }
}
