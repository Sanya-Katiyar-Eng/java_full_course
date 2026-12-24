
NOTES = {
    "atomic_variables": {
        "title": "Atomic Variables",
        "content": r"""
# Atomic Variables

## 1. Introduction

Atomic variables are classes provided by Java to perform thread-safe operations on shared variables without using explicit synchronization blocks for every operation.

They are available in the `java.util.concurrent.atomic` package.

Examples:
- AtomicInteger
- AtomicLong
- AtomicBoolean
- AtomicReference

## 2. Why Atomic Variables?

Consider two threads incrementing the same shared counter.

```java
count++;
```

This operation is not atomic. It involves reading, modifying and writing the value.

Two threads may read the same old value and overwrite each other's updates. This is called a race condition.

Atomic variables provide atomic operations for supported updates.

## 3. AtomicInteger

`AtomicInteger` is used for atomic operations on an integer value.

Example:

```java
import java.util.concurrent.atomic.AtomicInteger;

public class AtomicDemo {
    public static void main(String[] args) {
        AtomicInteger count = new AtomicInteger(0);

        count.incrementAndGet();
        count.addAndGet(5);

        System.out.println(count.get());
    }
}
```

Output:

```text
6
```

## 4. Important AtomicInteger Methods

| Method | Purpose |
|---|---|
| get() | Returns current value |
| set(value) | Sets a new value |
| incrementAndGet() | Increments and returns updated value |
| getAndIncrement() | Returns old value, then increments |
| decrementAndGet() | Decrements and returns updated value |
| addAndGet(n) | Adds n and returns updated value |
| getAndAdd(n) | Returns old value, then adds n |
| compareAndSet(expected, update) | Updates only if current value matches expected |
| getAndSet(value) | Replaces value and returns old value |

## 5. incrementAndGet() vs getAndIncrement()

```java
AtomicInteger x = new AtomicInteger(5);

System.out.println(x.incrementAndGet());
```

Output:

```text
6
```

The value is incremented first, then returned.

```java
AtomicInteger y = new AtomicInteger(5);

System.out.println(y.getAndIncrement());
System.out.println(y.get());
```

Output:

```text
5
6
```

The old value is returned first, then the value is incremented.

## 6. Compare and Set (CAS)

CAS stands for Compare-And-Set.

It checks whether the current value is equal to an expected value.

- If equal, it updates the value.
- Otherwise, it does not update the value.

Example:

```java
import java.util.concurrent.atomic.AtomicInteger;

public class CASTest {
    public static void main(String[] args) {
        AtomicInteger value = new AtomicInteger(10);

        boolean result = value.compareAndSet(10, 20);

        System.out.println(result);
        System.out.println(value.get());
    }
}
```

Output:

```text
true
20
```

If the expected value were 5, the update would fail.

## 7. AtomicLong and AtomicBoolean

```java
import java.util.concurrent.atomic.*;

public class AtomicTypes {
    public static void main(String[] args) {
        AtomicLong total = new AtomicLong(100);
        AtomicBoolean active = new AtomicBoolean(true);

        total.addAndGet(50);
        active.set(false);

        System.out.println(total.get());
        System.out.println(active.get());
    }
}
```

Output:

```text
150
false
```

## 8. AtomicReference

`AtomicReference` provides atomic updates to an object reference.

```java
import java.util.concurrent.atomic.AtomicReference;

public class ReferenceDemo {
    public static void main(String[] args) {
        AtomicReference<String> name =
            new AtomicReference<>("Aman");

        name.set("Sanya");

        System.out.println(name.get());
    }
}
```

## 9. Atomic Variables vs synchronized

| Atomic Variables | synchronized |
|---|---|
| Use atomic operations | Use intrinsic locks |
| Useful for individual shared values | Useful for critical sections involving multiple operations |
| Often implemented using CAS | Uses monitor locking |
| Do not automatically make a group of operations atomic | Can protect a complete block or method |

Atomic variables are not automatically the best choice for every concurrency problem.

## 10. Important Exam Points

- Atomic classes belong to `java.util.concurrent.atomic`.
- AtomicInteger is used for atomic integer updates.
- CAS means Compare-And-Set.
- `incrementAndGet()` returns the updated value.
- `getAndIncrement()` returns the old value.
- Atomic operations help prevent lost updates for supported operations.
- Atomic variables do not automatically make unrelated operations atomic.
"""
        ,
        "related": (
            ("Multithreading", "multithreading"),
            ("Synchronization", "synchronization"),
            ("Race Conditions and Deadlock", "race_conditions_deadlock"),
            ("Transient and Volatile Keywords", "transient_volatile_keywords"),
            ("Concurrency Utilities", "concurrency_utilities"),
        ),
    }
}
