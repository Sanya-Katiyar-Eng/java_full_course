
NOTES = {
    "concurrency_utilities": {
        "title": "Java Concurrency Utilities",
        "content": r"""
# Java Concurrency Utilities

Java provides high-level concurrency utilities in the `java.util.concurrent` package.

These utilities make it easier to manage multiple tasks and threads without manually creating and controlling every thread.

## 1. Why Concurrency Utilities?

Creating threads manually can become difficult when an application has many tasks.

Problems include:

- Creating too many threads.
- Managing thread lifecycles.
- Handling task results.
- Coordinating tasks.
- Shutting down threads safely.

Concurrency utilities provide reusable solutions.

## 2. Executor Framework

The Executor Framework separates task submission from thread management.

Important interfaces and classes:

- `Executor`
- `ExecutorService`
- `ScheduledExecutorService`
- `Executors`
- `Future`
- `Callable`

## 3. ExecutorService

`ExecutorService` manages a group of worker threads and executes submitted tasks.

Example:

```java
import java.util.concurrent.*;

public class ExecutorDemo {
    public static void main(String[] args) {
        ExecutorService service =
            Executors.newFixedThreadPool(2);

        service.submit(() ->
            System.out.println("Task 1"));

        service.submit(() ->
            System.out.println("Task 2"));

        service.shutdown();
    }
}
```

`newFixedThreadPool(2)` creates a thread pool with two worker threads.

Important methods:

| Method | Purpose |
|---|---|
| `execute()` | Submits a Runnable task |
| `submit()` | Submits a task and returns a Future |
| `shutdown()` | Stops accepting new tasks and finishes submitted tasks |
| `shutdownNow()` | Attempts to stop active tasks and returns tasks that did not start |
| `isShutdown()` | Checks whether shutdown has been initiated |
| `isTerminated()` | Checks whether all tasks have completed after shutdown |
| `awaitTermination()` | Waits for termination for a specified time |

## 4. Thread Pool

A thread pool is a group of reusable worker threads.

Instead of creating a new thread for every task, tasks are assigned to available workers.

Common factory methods:

- `Executors.newFixedThreadPool(n)`
- `Executors.newSingleThreadExecutor()`
- `Executors.newCachedThreadPool()`
- `Executors.newScheduledThreadPool(n)`

Use thread pools carefully. The appropriate pool size and queue strategy depend on the workload.

## 5. Runnable Interface

`Runnable` represents a task that does not return a result.

```java
Runnable task = () -> {
    System.out.println("Runnable task");
};
```

It has one abstract method:

```java
void run();
```

## 6. Callable Interface

`Callable` represents a task that can return a result and throw checked exceptions.

Its main method is:

```java
V call() throws Exception;
```

Example:

```java
import java.util.concurrent.*;

public class CallableDemo {
    public static void main(String[] args)
            throws Exception {

        ExecutorService service =
            Executors.newSingleThreadExecutor();

        Callable<Integer> task = () -> 10 + 20;

        Future<Integer> result = service.submit(task);

        System.out.println(result.get());

        service.shutdown();
    }
}
```

Output:

```text
30
```

## 7. Runnable vs Callable

| Runnable | Callable |
|---|---|
| Does not return a result | Returns a result |
| `run()` method | `call()` method |
| Cannot declare checked exceptions in its method signature | Can declare checked exceptions |
| Commonly used with `execute()` or `submit()` | Commonly used with `submit()` |
| Result is not returned by the task itself | Result can be obtained through Future |

## 8. Future Interface

A `Future` represents the result of an asynchronous computation.

Important methods:

- `get()` – waits for and retrieves the result.
- `isDone()` – checks whether the task is complete.
- `isCancelled()` – checks whether the task was cancelled.
- `cancel(boolean)` – attempts to cancel the task.

Example:

```java
import java.util.concurrent.*;

public class FutureDemo {
    public static void main(String[] args)
            throws Exception {

        ExecutorService service =
            Executors.newSingleThreadExecutor();

        Future<String> future = service.submit(() -> {
            Thread.sleep(500);
            return "Task completed";
        });

        System.out.println(future.get());

        service.shutdown();
    }
}
```

`get()` blocks until the result becomes available.

## 9. CompletableFuture

`CompletableFuture` supports asynchronous computation and chaining operations.

It implements both `Future` and `CompletionStage`.

Example:

```java
import java.util.concurrent.*;

public class CompletableFutureDemo {
    public static void main(String[] args) {
        CompletableFuture<Integer> future =
            CompletableFuture
                .supplyAsync(() -> 10)
                .thenApply(number -> number * 2);

        System.out.println(future.join());
    }
}
```

Output:

```text
20
```

Important methods:

| Method | Purpose |
|---|---|
| `supplyAsync()` | Starts an asynchronous task that returns a value |
| `runAsync()` | Starts an asynchronous task without a result |
| `thenApply()` | Transforms the previous result |
| `thenAccept()` | Consumes the previous result |
| `thenRun()` | Runs an action after completion |
| `thenCombine()` | Combines two completed results |
| `exceptionally()` | Handles an exception by providing a fallback result |
| `join()` | Waits for completion and returns the result |

## 10. ScheduledExecutorService

`ScheduledExecutorService` executes tasks after a delay or periodically.

Important methods:

- `schedule()`
- `scheduleAtFixedRate()`
- `scheduleWithFixedDelay()`

Example:

```java
import java.util.concurrent.*;
import java.util.concurrent.TimeUnit;

public class ScheduledDemo {
    public static void main(String[] args) {
        ScheduledExecutorService scheduler =
            Executors.newScheduledThreadPool(1);

        scheduler.schedule(
            () -> System.out.println("Executed after delay"),
            2,
            TimeUnit.SECONDS
        );

        scheduler.shutdown();
    }
}
```

## 11. Important Differences

| Feature | Future | CompletableFuture |
|---|---|---|
| Represents asynchronous result | Yes | Yes |
| Retrieve result | `get()` | `get()` or `join()` |
| Chain operations | Limited | Yes |
| Combine tasks | Limited | Yes |
| Built-in completion stages | No | Yes |

## 12. Important Exam Points

- Concurrency utilities are available in `java.util.concurrent`.
- ExecutorService manages task execution.
- A thread pool reuses worker threads.
- Runnable does not return a task result.
- Callable returns a result.
- Future represents a pending or completed result.
- `Future.get()` may block.
- `CompletableFuture` supports chaining asynchronous operations.
- `shutdown()` does not immediately terminate running tasks.
- `shutdownNow()` only attempts to interrupt active tasks.
- `ScheduledExecutorService` supports delayed and periodic execution.
"""
        ,
        "related": (
            ("Multithreading", "multithreading"),
            ("Thread Lifecycle and Methods", "thread_lifecycle_methods"),
            ("Synchronization", "synchronization"),
            ("Inter-Thread Communication", "inter_thread_communication"),
            ("Race Conditions and Deadlock", "race_conditions_deadlock"),
            ("Lambda Expressions", "lambda_expressions"),
            ("Functional Interfaces", "functional_interfaces"),
        ),
    }
}
