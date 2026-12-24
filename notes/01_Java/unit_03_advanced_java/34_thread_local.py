
NOTES = {
    "thread_local": {
        "title": "ThreadLocal in Java",
        "content": r"""
# ThreadLocal in Java

## 1. Introduction

`ThreadLocal` provides thread-local variables.

Each thread accessing a ThreadLocal variable gets its own independently initialized value.

Changes made by one thread do not directly affect the value stored for another thread.

It belongs to the `java.lang` package.

## 2. Why ThreadLocal?

Normally, when multiple threads share the same object, they may access the same instance variable.

ThreadLocal is useful when each thread needs its own copy of a value.

Examples:
- Per-thread user context.
- Per-thread date formatter state.
- Request-specific data in a server application.

## 3. Creating a ThreadLocal

```java
ThreadLocal<Integer> localValue =
    ThreadLocal.withInitial(() -> 0);
```

Important methods:

| Method | Purpose |
|---|---|
| get() | Gets current thread's value |
| set(value) | Sets current thread's value |
| remove() | Removes current thread's value |
| withInitial() | Creates a ThreadLocal with an initial value supplier |

## 4. Example

```java
public class ThreadLocalDemo {
    private static final ThreadLocal<Integer> value =
        ThreadLocal.withInitial(() -> 0);

    public static void main(String[] args) {
        Runnable task = () -> {
            value.set(10);

            System.out.println(
                Thread.currentThread().getName()
                + ": " + value.get()
            );
        };

        Thread t1 = new Thread(task);
        Thread t2 = new Thread(task);

        t1.start();
        t2.start();
    }
}
```

Both threads have their own ThreadLocal value.

Each prints `10`, but the stored values are independent.

## 5. remove() Method

The `remove()` method removes the current thread's value.

```java
ThreadLocal<String> user =
    ThreadLocal.withInitial(() -> "Guest");

user.set("Sanya");

System.out.println(user.get());

user.remove();

System.out.println(user.get());
```

Output:

```text
Sanya
Guest
```

After removal, the next `get()` initializes the value again.

## 6. ThreadLocal and Thread Safety

ThreadLocal reduces sharing of mutable state between threads.

However:
- It does not synchronize shared objects.
- It does not make objects stored inside it automatically thread-safe.
- A ThreadLocal value is associated with a thread, not with an entire application.

## 7. Memory Management Consideration

In thread pools, worker threads may remain alive for a long time.

If a ThreadLocal value is no longer required, call `remove()` to avoid retaining unnecessary data in a long-lived thread.

## 8. ThreadLocal vs Shared Variable

| ThreadLocal | Shared Variable |
|---|---|
| Separate value for each thread | Same variable can be accessed by multiple threads |
| Reduces direct sharing | Requires suitable coordination for mutable shared state |
| Uses get(), set(), remove() | Accessed through normal variable operations |
| Does not itself provide synchronization | May require locks or atomic operations |

## 9. Important Exam Points

- ThreadLocal belongs to `java.lang`.
- Each thread has its own ThreadLocal value.
- `get()` retrieves the current thread's value.
- `set()` changes the current thread's value.
- `remove()` removes the current thread's value.
- `withInitial()` supplies an initial value.
- ThreadLocal is useful for thread-specific data.
- It is not a replacement for synchronization when data is shared.
"""
        ,
        "related": (
            ("Multithreading", "multithreading"),
            ("Synchronization", "synchronization"),
            ("Atomic Variables", "atomic_variables"),
            ("Concurrency Utilities", "concurrency_utilities"),
        ),
    }
}
