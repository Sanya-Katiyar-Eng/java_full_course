
NOTES = {
    "exchanger": {
        "title": "Exchanger in Java",
        "content": r"""
# Exchanger in Java

## 1. Introduction

`Exchanger` is a synchronization utility that allows two threads to exchange objects with each other at a common synchronization point.

It belongs to `java.util.concurrent`.

Each thread provides an object and waits until another thread arrives.

The two threads then receive each other's objects.

## 2. Creating an Exchanger

```java
Exchanger<String> exchanger = new Exchanger<>();
```

The generic type specifies the type of object exchanged.

## 3. Important Method

`exchange(V value)`

- Sends the current thread's object.
- Waits for another thread.
- Returns the object supplied by the other thread.

It can throw `InterruptedException`.

An overloaded form accepts a timeout.

## 4. Example

```java
import java.util.concurrent.Exchanger;

public class ExchangerDemo {
    public static void main(String[] args) {
        Exchanger<String> exchanger = new Exchanger<>();

        Thread t1 = new Thread(() -> {
            try {
                String received = exchanger.exchange("Apple");
                System.out.println("Thread 1 received: " + received);
            } catch (InterruptedException e) {
                Thread.currentThread().interrupt();
            }
        });

        Thread t2 = new Thread(() -> {
            try {
                String received = exchanger.exchange("Mango");
                System.out.println("Thread 2 received: " + received);
            } catch (InterruptedException e) {
                Thread.currentThread().interrupt();
            }
        });

        t1.start();
        t2.start();
    }
}
```

Possible output:

```text
Thread 1 received: Mango
Thread 2 received: Apple
```

## 5. Real-Life Applications

- Exchanging data between two worker threads.
- Passing buffers between producer and consumer threads.
- Coordinating two processing stages.

## 6. Exchanger vs BlockingQueue

| Exchanger | BlockingQueue |
|---|---|
| Exchanges objects between two threads | Transfers elements through a queue |
| Both parties meet for exchange | Producer and consumer need not meet simultaneously |
| One-to-one exchange | Supports multiple producers and consumers |
| Uses exchange() | Uses put() and take() |

## 7. Important Exam Points

- Exchanger belongs to `java.util.concurrent`.
- It is designed for two-thread data exchange.
- `exchange()` sends and receives an object.
- Both participating threads wait for each other.
- It can be used for buffer swapping.
"""
        ,
        "related": (
            ("Inter-Thread Communication", "inter_thread_communication"),
            ("CountDownLatch and CyclicBarrier", "latches_and_barriers"),
            ("Phaser", "phaser"),
            ("Concurrency Utilities", "concurrency_utilities"),
        ),
    }
}
