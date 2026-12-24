
NOTES = {
    "atomic_variables": {
        "title": "Atomic Variables",
        "content": """
## Atomic Variables

Atomic variables are classes in Java that provide thread-safe operations
on individual variables without requiring traditional synchronization.

They are available in the `java.util.concurrent.atomic` package.

### Common Atomic Classes

- AtomicInteger
- AtomicLong
- AtomicBoolean
- AtomicReference

### Example

```java
import java.util.concurrent.atomic.AtomicInteger;

public class Main {
    public static void main(String[] args) {
        AtomicInteger count = new AtomicInteger(0);

        count.incrementAndGet();
        count.incrementAndGet();

        System.out.println(count.get());
    }
}
```

### Important Methods

| Method | Purpose |
|---|---|
| get() | Returns current value |
| set() | Updates value |
| incrementAndGet() | Increments and returns new value |
| getAndIncrement() | Returns old value, then increments |
| decrementAndGet() | Decrements and returns new value |
| compareAndSet() | Updates value if expected value matches |

### Advantages

- Thread-safe operations.
- Reduces the need for synchronization.
- Useful in concurrent programming.
- Uses Compare-And-Swap (CAS) internally.

### Exam Points

- Package: java.util.concurrent.atomic
- AtomicInteger is commonly used for thread-safe counters.
- CAS stands for Compare-And-Swap.
"""
    }
}
