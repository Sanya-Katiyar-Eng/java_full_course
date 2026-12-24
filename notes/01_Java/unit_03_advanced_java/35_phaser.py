
NOTES = {
    "phaser": {
        "title": "Phaser in Java",
        "content": r"""
# Phaser in Java

## 1. Introduction

`Phaser` is a synchronization barrier that allows multiple threads to coordinate their execution in phases.

It belongs to `java.util.concurrent`.

Unlike CountDownLatch and CyclicBarrier, Phaser supports:
- Multiple phases.
- Dynamic registration of parties.
- Deregistration of parties.
- Reusable synchronization.

A party is a registered participant in a Phaser.

## 2. Important Methods

| Method | Purpose |
|---|---|
| register() | Registers a new party |
| bulkRegister(n) | Registers multiple parties |
| arrive() | Signals arrival without waiting |
| arriveAndAwaitAdvance() | Signals arrival and waits for the next phase |
| arriveAndDeregister() | Signals arrival and deregisters the party |
| getPhase() | Returns current phase number |
| getRegisteredParties() | Returns registered party count |
| getArrivedParties() | Returns arrived party count |
| isTerminated() | Checks whether Phaser is terminated |

## 3. Basic Example

```java
import java.util.concurrent.Phaser;

public class PhaserDemo {
    public static void main(String[] args) {
        Phaser phaser = new Phaser(2);

        Runnable task = () -> {
            String name = Thread.currentThread().getName();

            System.out.println(name + " completed phase 0");

            phaser.arriveAndAwaitAdvance();

            System.out.println(name + " completed phase 1");

            phaser.arriveAndDeregister();
        };

        new Thread(task, "Thread-1").start();
        new Thread(task, "Thread-2").start();
    }
}
```

Both threads wait at the phase barrier until the required parties arrive.

## 4. Dynamic Registration

A Phaser allows participants to register or deregister dynamically.

```java
Phaser phaser = new Phaser(1);

phaser.register();
phaser.register();

System.out.println(phaser.getRegisteredParties());
```

Output:

```text
3
```

The initial constructor argument represents the number of initially registered parties.

## 5. Phaser vs CyclicBarrier

| Phaser | CyclicBarrier |
|---|---|
| Supports dynamic registration | Fixed number of parties |
| Supports deregistration | No party deregistration |
| Supports multiple phases | Reusable barrier |
| More flexible | Simpler barrier coordination |
| Can be terminated | Can be reset |

## 6. Important Exam Points

- Phaser belongs to `java.util.concurrent`.
- It is useful for multi-phase synchronization.
- Parties can register dynamically.
- `arriveAndAwaitAdvance()` waits for phase advancement.
- `arriveAndDeregister()` removes a party after arrival.
- Phaser is more flexible than CyclicBarrier for changing participants.
"""
        ,
        "related": (
            ("CountDownLatch and CyclicBarrier", "latches_and_barriers"),
            ("Multithreading", "multithreading"),
            ("Concurrency Utilities", "concurrency_utilities"),
        ),
    }
}

