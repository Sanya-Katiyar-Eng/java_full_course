
NOTES = {
    "locks_and_conditions": {
        "title": "Locks and Conditions",
        "content": r"""
# Locks and Conditions in Java

## 1. Introduction

Java provides explicit locking mechanisms through the `java.util.concurrent.locks` package.

The `Lock` interface provides more flexible locking operations than the basic `synchronized` keyword.

Important classes and interfaces:

- Lock
- ReentrantLock
- ReadWriteLock
- ReentrantReadWriteLock
- Condition

## 2. Lock Interface

A Lock controls access to a shared resource.

Important methods:

| Method | Purpose |
|---|---|
| lock() | Acquires the lock |
| unlock() | Releases the lock |
| tryLock() | Attempts to acquire the lock without waiting indefinitely |
| lockInterruptibly() | Acquires the lock while allowing interruption |
| newCondition() | Creates a Condition associated with the lock |

Always release a lock in a `finally` block.

## 3. ReentrantLock

`ReentrantLock` is an implementation of the Lock interface.

It allows the thread that already owns the lock to acquire it again.

Example:

```java
import java.util.concurrent.locks.ReentrantLock;

class Counter {
    private int count = 0;

    private final ReentrantLock lock =
        new ReentrantLock();

    void increment() {
        lock.lock();

        try {
            count++;
        } finally {
            lock.unlock();
        }
    }

    int getCount() {
        return count;
    }
}

public class LockDemo {
    public static void main(String[] args) {
        Counter c = new Counter();

        c.increment();
        c.increment();

        System.out.println(c.getCount());
    }
}
```

Output:

```text
2
```

## 4. Reentrant Property

Reentrant means a thread that already holds a lock can acquire the same lock again.

The lock maintains a hold count.

The same thread must release the lock the corresponding number of times before another thread can acquire it.

## 5. tryLock()

`tryLock()` attempts to acquire a lock.

It returns:
- `true` if the lock is acquired.
- `false` if the lock is not available.

Example:

```java
import java.util.concurrent.locks.ReentrantLock;

public class TryLockDemo {
    public static void main(String[] args) {
        ReentrantLock lock = new ReentrantLock();

        if (lock.tryLock()) {
            try {
                System.out.println("Lock acquired");
            } finally {
                lock.unlock();
            }
        } else {
            System.out.println("Lock unavailable");
        }
    }
}
```

## 6. ReadWriteLock

`ReadWriteLock` maintains two locks:

- Read lock
- Write lock

Multiple threads can hold the read lock simultaneously, provided no thread holds the write lock.

The write lock is exclusive.

It is useful when:
- Read operations are frequent.
- Write operations are less frequent.
- Shared data requires controlled access.

`ReentrantReadWriteLock` is a common implementation.

## 7. Condition Interface

A Condition allows threads to wait for a particular condition and be signalled when it may have changed.

It is associated with a Lock.

Important methods:

- `await()` – waits and releases the associated lock while waiting.
- `signal()` – wakes one waiting thread.
- `signalAll()` – wakes all waiting threads.

Example:

```java
import java.util.concurrent.locks.*;

class SharedBuffer {
    private final Lock lock = new ReentrantLock();
    private final Condition available = lock.newCondition();

    private boolean ready = false;

    void waitForData() throws InterruptedException {
        lock.lock();

        try {
            while (!ready) {
                available.await();
            }

            System.out.println("Data is ready");
        } finally {
            lock.unlock();
        }
    }

    void provideData() {
        lock.lock();

        try {
            ready = true;
            available.signalAll();
        } finally {
            lock.unlock();
        }
    }
}
```

The waiting condition should be checked in a loop because a thread can wake up without the condition being satisfied.

## 8. synchronized vs Lock

| synchronized | Lock |
|---|---|
| Language keyword | Interface |
| Lock is acquired automatically | Lock is acquired explicitly |
| Lock released automatically when block exits | Must release explicitly |
| No direct tryLock() | Supports tryLock() |
| Basic monitor-based locking | More flexible locking features |
| Supports wait/notify through object monitor | Supports Condition objects |

## 9. Important Exam Points

- Lock belongs to `java.util.concurrent.locks`.
- ReentrantLock is an implementation of Lock.
- A reentrant lock can be acquired repeatedly by its owning thread.
- `tryLock()` does not wait indefinitely.
- `unlock()` should be called in `finally`.
- ReadWriteLock supports shared read access and exclusive write access.
- Condition provides await(), signal() and signalAll().
- Condition is associated with a Lock.
"""
        ,
        "related": (
            ("Synchronization", "synchronization"),
            ("Inter-Thread Communication", "inter_thread_communication"),
            ("Race Conditions and Deadlock", "race_conditions_deadlock"),
            ("Multithreading", "multithreading"),
            ("Concurrency Utilities", "concurrency_utilities"),
        ),
    }
}
