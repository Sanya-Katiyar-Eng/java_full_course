
NOTES = {
    "inter_thread_communication": {
        "title": "Inter-Thread Communication in Java",
        "unit": "Unit III - Advanced Java",
        "sections": [
            {
                "heading": "1. Introduction",
                "body": '''
Inter-thread communication is a mechanism that allows synchronized threads to communicate and coordinate their activities.

Java provides three important methods of the Object class:

- `wait()`
- `notify()`
- `notifyAll()`

These methods are used when one thread needs to wait for a condition while another thread changes that condition.

**Example:** In a producer-consumer problem, the producer creates data and the consumer consumes it.
'''
            },
            {
                "heading": "2. wait() Method",
                "body": '''
The `wait()` method causes the current thread to wait until another thread calls `notify()` or `notifyAll()` on the same object's monitor, or until it is interrupted.

Important points:
- It belongs to the Object class.
- It must be called while owning the object's monitor.
- It releases that object's monitor while waiting.
- It can throw InterruptedException.
- It reacquires the monitor before returning.

**Syntax:**

```java id="2g2f8m"
synchronized (obj) {
    obj.wait();
}
```
'''
            },
            {
                "heading": "3. notify() Method",
                "body": '''
The `notify()` method wakes up one thread waiting on the same object's monitor.

If multiple threads are waiting, the JVM chooses one of them. The choice is not guaranteed.

The awakened thread cannot continue until it reacquires the monitor lock.

**Syntax:**

```java id="c7p8vz"
synchronized (obj) {
    obj.notify();
}
```
'''
            },
            {
                "heading": "4. notifyAll() Method",
                "body": '''
The `notifyAll()` method wakes up all threads waiting on the same object's monitor.

They compete to reacquire the monitor lock. Only one can hold that monitor at a time.

**Difference:**

| notify() | notifyAll() |
|---|---|
| Wakes one waiting thread | Wakes all waiting threads |
| JVM selects the thread | All waiting threads become eligible to compete |
| Other waiting threads remain waiting | Other threads can proceed after acquiring the lock and rechecking the condition |
'''
            },
            {
                "heading": "5. Producer-Consumer Problem",
                "body": '''
The producer-consumer problem is a classic synchronization problem.

- Producer generates data.
- Consumer uses the generated data.
- Producer must wait if the shared buffer is full.
- Consumer must wait if the shared buffer is empty.

A shared object coordinates both threads using wait() and notifyAll().

**Important:** Always check the condition inside a `while` loop after waking up. A thread may wake up without the condition being satisfied.
'''
            },
            {
                "heading": "6. Important Rules",
                "body": '''
1. wait(), notify() and notifyAll() belong to Object.
2. They must be called while holding the same object's monitor.
3. Calling them without owning the monitor causes IllegalMonitorStateException.
4. wait() releases the monitor.
5. sleep() does not release a monitor lock.
6. notify() does not immediately release the lock.
7. The awakened thread must reacquire the monitor before continuing.
'''
            }
        ],
        "code": '''class SharedData {

    private boolean available = false;
    private int value;

    synchronized void produce(int data)
            throws InterruptedException {

        while (available) {
            wait();
        }

        value = data;
        available = true;

        System.out.println("Produced: " + value);
        notifyAll();
    }

    synchronized void consume()
            throws InterruptedException {

        while (!available) {
            wait();
        }

        System.out.println("Consumed: " + value);
        available = false;

        notifyAll();
    }
}

public class Main {

    public static void main(String[] args) {

        SharedData data = new SharedData();

        Thread producer = new Thread(() -> {
            try {
                data.produce(100);
            }
            catch (InterruptedException e) {
                Thread.currentThread().interrupt();
            }
        });

        Thread consumer = new Thread(() -> {
            try {
                data.consume();
            }
            catch (InterruptedException e) {
                Thread.currentThread().interrupt();
            }
        });

        consumer.start();
        producer.start();
    }
}''',
        "output": '''Possible output:
Produced: 100
Consumed: 100''',
        "related": [
            ("Multithreading", "multithreading"),
            ("Thread Life Cycle and Methods", "thread_lifecycle_methods"),
            ("Synchronization", "synchronization")
        ],
        "exam_points": [
            "wait(), notify() and notifyAll() belong to Object class.",
            "wait() releases the object's monitor.",
            "sleep() does not release monitor locks.",
            "notify() wakes one waiting thread.",
            "notifyAll() wakes all waiting threads on the same monitor.",
            "The awakened thread must reacquire the monitor.",
            "These methods must be called while owning the monitor.",
            "IllegalMonitorStateException occurs if called without owning the monitor.",
            "Use while loops to recheck waiting conditions.",
            "Producer-consumer is a classic inter-thread communication problem."
        ]
    }
}
