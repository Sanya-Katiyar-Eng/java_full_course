
NOTES = {
    "synchronization": {
        "title": "Synchronization in Java",
        "unit": "Unit III - Advanced Java",
        "sections": [
            {
                "heading": "1. Introduction to Synchronization",
                "body": '''
Synchronization is a mechanism used to control access to shared resources by multiple threads.

When multiple threads access and modify the same data simultaneously, incorrect or inconsistent results may occur.

Synchronization helps prevent such problems by allowing only one thread at a time to execute a protected critical section using the same monitor lock.

**Example:** Two threads withdrawing money from the same bank account.

**Main purpose:**
- Prevent race conditions.
- Maintain data consistency.
- Protect shared resources.
- Coordinate concurrent execution.
'''
            },
            {
                "heading": "2. Race Condition",
                "body": '''
A race condition occurs when the result of a program depends on the unpredictable timing or ordering of multiple threads accessing shared data.

Suppose a shared variable `count` has value 0.

Two threads execute:

```java
count++;
```

This operation involves reading, incrementing and writing the value. Without synchronization, both threads may read the same old value and overwrite each other's updates.

This is called a lost update.

**Important:** Synchronization can prevent race conditions when all relevant accesses use the same locking discipline.
'''
            },
            {
                "heading": "3. Critical Section",
                "body": '''
A critical section is a part of a program where shared resources are accessed or modified.

Only one thread should execute a particular critical section at a time when mutual exclusion is required.

**Example:**

```java
synchronized void withdraw() {
    // access shared account balance
}
```

The synchronized method protects the critical section using the object's monitor lock.
'''
            },
            {
                "heading": "4. synchronized Method",
                "body": '''
A synchronized instance method allows only one thread at a time to execute synchronized instance methods protected by the same object's monitor.

**Syntax:**

```java
synchronized void display() {
    // critical section
}
```

**Example:**

```java
class Counter {

    synchronized void printCount() {
        for (int i = 1; i <= 5; i++) {
            System.out.println(i);
        }
    }
}
```

For an instance synchronized method, the lock is associated with the current object (`this`).
'''
            },
            {
                "heading": "5. synchronized Block",
                "body": '''
A synchronized block allows synchronization of only a specific section of code instead of the entire method.

**Syntax:**

```java
synchronized (lockObject) {
    // critical section
}
```

**Example:**

```java
class Counter {

    void display() {

        synchronized (this) {
            System.out.println("Synchronized block");
        }
    }
}
```

**Advantage:** It can reduce the amount of code executed while holding a lock.
'''
            },
            {
                "heading": "6. Static Synchronization",
                "body": '''
A static synchronized method locks the Class object associated with that class.

**Example:**

```java
class Printer {

    static synchronized void print() {
        System.out.println("Static synchronized method");
    }
}
```

Its lock is different from the object monitor used by an instance synchronized method.

**Remember:**
- Instance synchronized method → object-level lock.
- Static synchronized method → class-level lock.
'''
            },
            {
                "heading": "7. Interference Between Threads",
                "body": '''
Thread interference occurs when multiple threads perform operations on shared data without suitable coordination.

For example, two threads updating the same bank balance may produce an incorrect result if their operations overlap.

Synchronization provides mutual exclusion for code protected by the same monitor.
'''
            },
            {
                "heading": "8. Advantages and Limitations",
                "body": '''
**Advantages:**
- Prevents concurrent access to protected critical sections.
- Helps maintain shared data consistency.
- Provides mutual exclusion.
- Establishes visibility guarantees when locks are properly used.

**Limitations:**
- Excessive synchronization can reduce performance.
- Incorrect locking can cause deadlocks.
- Threads may spend time waiting for locks.
- Poor lock design can reduce concurrency.
'''
            }
        ],
        "code": '''class Counter {

    private int count = 0;

    synchronized void increment() {
        count++;
    }

    int getCount() {
        return count;
    }
}

public class Main {

    public static void main(String[] args)
            throws InterruptedException {

        Counter counter = new Counter();

        Thread t1 = new Thread(() -> {
            for (int i = 0; i < 1000; i++) {
                counter.increment();
            }
        });

        Thread t2 = new Thread(() -> {
            for (int i = 0; i < 1000; i++) {
                counter.increment();
            }
        });

        t1.start();
        t2.start();

        t1.join();
        t2.join();

        System.out.println(counter.getCount());
    }
}''',
        "output": '''2000''',
        "related": [
            ("Multithreading in Java", "multithreading"),
            ("Thread Life Cycle and Methods", "thread_lifecycle_methods")
        ],
        "exam_points": [
            "Synchronization controls access to shared resources.",
            "Race condition occurs due to unsynchronized concurrent access.",
            "Critical section accesses shared resources.",
            "synchronized instance method uses the object's monitor.",
            "synchronized block locks the specified monitor object.",
            "Static synchronized method locks the Class object.",
            "Only threads using the same monitor are mutually excluded by that monitor.",
            "Synchronization helps prevent lost updates.",
            "Excessive synchronization can reduce performance.",
            "Incorrect lock ordering can cause deadlock."
        ]
    }
}
