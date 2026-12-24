
NOTES = {
    "thread_lifecycle_methods": {
        "title": "Thread Life Cycle and Thread Methods",
        "unit": "Unit III - Advanced Java",
        "sections": [
            {
                "heading": "1. Thread Life Cycle",
                "body": '''
The thread life cycle describes the different states through which a thread passes during its execution.

Java defines six official thread states in the `Thread.State` enum.

**Six thread states:**

1. **NEW:** Thread object is created, but start() has not been called.
2. **RUNNABLE:** Thread is eligible to run or is running. Java combines ready and running into this state.
3. **BLOCKED:** Thread is waiting to acquire a monitor lock.
4. **WAITING:** Thread waits indefinitely for another thread to perform an action.
5. **TIMED_WAITING:** Thread waits for a specified period.
6. **TERMINATED:** Thread has completed execution.

**Important:** RUNNING is commonly used in conceptual diagrams, but it is not a separate official Java Thread.State value.
'''
            },
            {
                "heading": "2. Thread Life Cycle Diagram",
                "body": '''
```text
             NEW
              |
            start()
              |
              v
          RUNNABLE
              |
       Scheduler selects
              |
              v
          Executing
          /   |    \\
         /    |     \\
     sleep() wait()  Lock unavailable
       |      |          |
       v      v          v
 TIMED_WAITING WAITING  BLOCKED
       |      |          |
       +------+----------+
              |
       Becomes eligible
              |
              v
          RUNNABLE
              |
       run() completes
              |
              v
         TERMINATED
```

The diagram is conceptual. In Java, executing is included within RUNNABLE.
'''
            },
            {
                "heading": "3. start() Method",
                "body": '''
The `start()` method starts a new thread of execution.

It causes the JVM to invoke the thread's `run()` method on the new thread.

**Example:**

```java
class MyThread extends Thread {
    public void run() {
        System.out.println("Running");
    }
}

public class Main {
    public static void main(String[] args) {
        MyThread t = new MyThread();
        t.start();
    }
}
```

**Exam point:** Calling start() more than once on the same Thread object causes IllegalThreadStateException.
'''
            },
            {
                "heading": "4. run() Method",
                "body": '''
The `run()` method contains the task performed by a thread.

It can be overridden in a Thread subclass or supplied through a Runnable object.

Calling `run()` directly executes it like an ordinary method in the current thread. It does not create a new thread.
'''
            },
            {
                "heading": "5. sleep() Method",
                "body": '''
The `sleep()` method pauses the currently executing thread for a specified duration.

**Syntax:**

```java
Thread.sleep(1000);
```

The time is measured in milliseconds.

- 1000 milliseconds = 1 second.
- sleep() is a static method of Thread.
- It can throw InterruptedException.
- It does not release locks held by the sleeping thread.

**State:** During the sleep period, the thread enters TIMED_WAITING.
'''
            },
            {
                "heading": "6. join() Method",
                "body": '''
The `join()` method makes the current thread wait until another thread completes.

**Example:**

```java
class MyThread extends Thread {

    public void run() {
        System.out.println("Child thread");
    }
}

public class Main {
    public static void main(String[] args)
            throws InterruptedException {

        MyThread t = new MyThread();
        t.start();

        t.join();

        System.out.println("Main thread");
    }
}
```

**Output:**

```text
Child thread
Main thread
```

Without join(), the order is not guaranteed.

**Exam point:** join() can cause WAITING or TIMED_WAITING depending on which overload is used.
'''
            },
            {
                "heading": "7. yield() Method",
                "body": '''
The `yield()` method is a static method that hints to the scheduler that the current thread is willing to yield its processor time.

**Example:**

```java
Thread.yield();
```

Important:
- It is only a scheduling hint.
- The scheduler may ignore it.
- It does not guarantee that another thread will execute immediately.
'''
            },
            {
                "heading": "8. interrupt() Method",
                "body": '''
The `interrupt()` method requests interruption of a thread.

It sets the thread's interrupt status. If the thread is blocked in certain interruptible methods such as sleep(), wait() or join(), it may receive InterruptedException and its interrupt status is cleared.

**Example:**

```java
class MyThread extends Thread {

    public void run() {
        try {
            Thread.sleep(5000);
        }
        catch (InterruptedException e) {
            System.out.println("Thread interrupted");
        }
    }
}

public class Main {
    public static void main(String[] args) {
        MyThread t = new MyThread();
        t.start();
        t.interrupt();
    }
}
```

**Important:** interrupt() requests interruption; it does not forcibly terminate a thread.
'''
            },
            {
                "heading": "9. Important Thread Methods",
                "body": '''
| Method | Purpose |
|---|---|
| start() | Starts a new thread |
| run() | Defines thread task |
| sleep() | Pauses current thread |
| join() | Waits for another thread |
| yield() | Hints scheduler to yield |
| interrupt() | Requests interruption |
| isAlive() | Checks whether thread has started and not terminated |
| currentThread() | Returns current thread |
| getName() | Returns thread name |
| setName() | Changes thread name |
| getPriority() | Returns priority |
| setPriority() | Sets priority |
| getState() | Returns current thread state |
| isInterrupted() | Checks interrupt status of a thread |

**Note:** `Thread.interrupted()` is a static method that checks and clears the current thread's interrupt status. `isInterrupted()` does not clear it.
'''
            }
        ],
        "code": '''class MyThread extends Thread {

    public void run() {
        try {
            for (int i = 1; i <= 3; i++) {
                System.out.println(
                    Thread.currentThread().getName()
                    + " : " + i
                );

                Thread.sleep(500);
            }
        }
        catch (InterruptedException e) {
            System.out.println("Thread interrupted");
        }
    }
}

public class Main {

    public static void main(String[] args)
            throws InterruptedException {

        MyThread t = new MyThread();

        System.out.println(t.getState());

        t.start();

        System.out.println(t.isAlive());

        t.join();

        System.out.println(t.getState());
    }
}''',
        "output": '''Possible output:

NEW
true
Thread-0 : 1
Thread-0 : 2
Thread-0 : 3
TERMINATED''',
        "related": [
            ("Multithreading in Java", "multithreading"),
            ("Exception Handling", "exception_handling"),
            ("throw, throws and finally", "throw_throws_finally")
        ],
        "exam_points": [
            "Java has six official thread states.",
            "NEW means thread object created but not started.",
            "RUNNABLE includes ready and running.",
            "BLOCKED means waiting for a monitor lock.",
            "WAITING means waiting indefinitely.",
            "TIMED_WAITING means waiting for a specified time.",
            "TERMINATED means execution has completed.",
            "sleep() is static and pauses the current thread.",
            "sleep() does not release monitor locks.",
            "join() waits for another thread to complete.",
            "yield() is only a scheduling hint.",
            "interrupt() requests interruption, not forced termination.",
            "Calling start() twice on the same thread throws IllegalThreadStateException."
        ]
    }
}
