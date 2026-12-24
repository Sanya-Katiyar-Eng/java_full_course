
NOTES = {
    "multithreading": {
        "title": "Multithreading in Java",
        "unit": "Unit III - Advanced Java",
        "sections": [
            {
                "heading": "1. Introduction to Multithreading",
                "body": '''
Multithreading is a Java feature that allows multiple threads to execute concurrently within a single program.

A **thread** is the smallest unit of execution within a process.

A Java program can contain multiple threads performing different tasks.

**Example:** A music application can play music, download files and respond to user input concurrently.

**Advantages:**
- Better CPU utilization.
- Improved application responsiveness.
- Concurrent execution of tasks.
- Efficient use of resources.
- Useful for background operations.
'''
            },
            {
                "heading": "2. Process vs Thread",
                "body": '''
| Process | Thread |
|---|---|
| Program in execution | Unit of execution within a process |
| Has its own memory space | Shares process memory |
| Creation is comparatively expensive | Creation is comparatively lightweight |
| Communication is comparatively complex | Threads communicate through shared memory |
| Independent execution environment | Exists inside a process |

**Important:** Threads share heap memory and process resources, but each thread has its own stack and execution state.
'''
            },
            {
                "heading": "3. Creating Threads by Extending Thread Class",
                "body": '''
One way to create a thread is to extend the `Thread` class and override its `run()` method.

**Example:**

```java
class MyThread extends Thread {

    public void run() {
        System.out.println("Thread is running");
    }
}

public class Main {
    public static void main(String[] args) {

        MyThread t = new MyThread();
        t.start();
    }
}
```

The `start()` method creates a new thread of execution and the JVM invokes its `run()` method.

**Important:** Calling `run()` directly does not start a new thread.
'''
            },
            {
                "heading": "4. Creating Threads by Implementing Runnable",
                "body": '''
Another way to create a thread is to implement the `Runnable` interface.

**Example:**

```java
class MyTask implements Runnable {

    public void run() {
        System.out.println("Runnable thread running");
    }
}

public class Main {
    public static void main(String[] args) {

        MyTask task = new MyTask();

        Thread t = new Thread(task);
        t.start();
    }
}
```

**Advantages:**
- The class can extend another class.
- Task logic is separated from thread management.
- The same Runnable task can be used by multiple threads.
'''
            },
            {
                "heading": "5. Thread Class vs Runnable Interface",
                "body": '''
| Thread Class | Runnable Interface |
|---|---|
| Extend Thread | Implement Runnable |
| Cannot extend another class at the same time | Can extend another class |
| Task and thread management are combined | Task and thread management are separated |
| Less flexible for shared task design | More flexible |
| Thread object itself represents the task and thread | Runnable represents the task |

**Exam point:** Java supports multiple interface implementation, so Runnable is often preferred when a class needs to extend another class.
'''
            },
            {
                "heading": "6. Main Thread",
                "body": '''
Every Java application starts with a main thread.

The JVM creates the main thread and executes the `main()` method inside it.

**Example:**

```java
public class Main {
    public static void main(String[] args) {

        System.out.println(
            Thread.currentThread().getName()
        );
    }
}
```

**Output:**

```text
main
```

`Thread.currentThread()` returns the currently executing thread.
'''
            },
            {
                "heading": "7. Thread Priorities",
                "body": '''
Java provides thread priorities to indicate the relative importance of threads to the scheduler.

Priority values range from 1 to 10.

| Constant | Value |
|---|---:|
| MIN_PRIORITY | 1 |
| NORM_PRIORITY | 5 |
| MAX_PRIORITY | 10 |

Methods:
- `setPriority(int priority)`
- `getPriority()`

**Example:**

```java
Thread t = new Thread();
t.setPriority(Thread.MAX_PRIORITY);

System.out.println(t.getPriority());
```

**Output:**

```text
10
```

**Important:** Thread priority is only a scheduling hint. It does not guarantee execution order.
'''
            }
        ],
        "code": '''class MyTask implements Runnable {

    public void run() {
        for (int i = 1; i <= 5; i++) {
            System.out.println(
                Thread.currentThread().getName()
                + " : " + i
            );
        }
    }
}

public class Main {

    public static void main(String[] args) {

        MyTask task = new MyTask();

        Thread t1 = new Thread(task, "Thread-1");
        Thread t2 = new Thread(task, "Thread-2");

        t1.start();
        t2.start();
    }
}''',
        "output": '''Possible output (order may vary):

Thread-1 : 1
Thread-2 : 1
Thread-1 : 2
Thread-2 : 2
Thread-2 : 3
Thread-1 : 3
Thread-1 : 4
Thread-2 : 4
Thread-1 : 5
Thread-2 : 5''',
        "related": [
            ("Interfaces in Java", "interfaces"),
            ("Exception Handling", "exception_handling")
        ],
        "exam_points": [
            "A thread is the smallest unit of execution.",
            "Java supports multithreading.",
            "The main thread executes the main() method.",
            "Thread can be created by extending Thread.",
            "Thread can be created by implementing Runnable.",
            "start() starts a new thread.",
            "Calling run() directly does not start a new thread.",
            "Thread priorities range from 1 to 10.",
            "Normal thread priority is 5.",
            "Thread priority does not guarantee execution order.",
            "Runnable is a functional interface.",
            "Thread.currentThread() returns the current thread."
        ]
    }
}
