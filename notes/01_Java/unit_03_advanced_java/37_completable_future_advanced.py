
NOTES = {
    "completable_future_advanced": {
        "title": "Advanced CompletableFuture",
        "content": r"""
# Advanced CompletableFuture

## 1. Introduction

`CompletableFuture` represents an asynchronous computation that can be completed in the future.

It supports chaining, combining and handling asynchronous operations.

It implements:
- Future
- CompletionStage

It belongs to `java.util.concurrent`.

## 2. Creating a CompletableFuture

### supplyAsync()

Runs an asynchronous task that returns a value.

```java
CompletableFuture<Integer> future =
    CompletableFuture.supplyAsync(() -> 100);
```

### runAsync()

Runs an asynchronous task without returning a value.

```java
CompletableFuture<Void> future =
    CompletableFuture.runAsync(
        () -> System.out.println("Task running")
    );
```

## 3. thenApply()

Transforms the result of the previous stage.

```java
CompletableFuture<Integer> result =
    CompletableFuture.supplyAsync(() -> 10)
        .thenApply(x -> x * 2);

System.out.println(result.join());
```

Output:

```text
20
```

## 4. thenAccept()

Consumes the previous result without returning another value.

```java
CompletableFuture.supplyAsync(() -> "Java")
    .thenAccept(value -> System.out.println(value));
```

## 5. thenRun()

Executes an action after the previous stage completes.

It does not receive the previous result.

```java
CompletableFuture.supplyAsync(() -> 10)
    .thenRun(() -> System.out.println("Finished"));
```

## 6. thenCompose()

Used to chain another asynchronous operation that itself returns a CompletionStage.

```java
CompletableFuture<Integer> result =
    CompletableFuture.supplyAsync(() -> 10)
        .thenCompose(x ->
            CompletableFuture.supplyAsync(() -> x * 3)
        );

System.out.println(result.join());
```

Output:

```text
30
```

## 7. thenCombine()

Combines the results of two independent stages.

```java
CompletableFuture<Integer> first =
    CompletableFuture.supplyAsync(() -> 10);

CompletableFuture<Integer> second =
    CompletableFuture.supplyAsync(() -> 20);

CompletableFuture<Integer> combined =
    first.thenCombine(second, (a, b) -> a + b);

System.out.println(combined.join());
```

Output:

```text
30
```

## 8. allOf() and anyOf()

### allOf()

Completes when all supplied futures complete.

```java
CompletableFuture<Void> all =
    CompletableFuture.allOf(first, second);
```

It returns `CompletableFuture<Void>`. Individual results can be retrieved from the original futures after completion.

### anyOf()

Completes when any one of the supplied futures completes.

```java
CompletableFuture<Object> any =
    CompletableFuture.anyOf(first, second);
```

## 9. Exception Handling

### exceptionally()

Provides a fallback result if the computation fails.

```java
CompletableFuture<Integer> future =
    CompletableFuture.supplyAsync(() -> {
        throw new RuntimeException("Error");
    }).exceptionally(error -> -1);

System.out.println(future.join());
```

Output:

```text
-1
```

### handle()

Handles both successful and exceptional completion.

```java
CompletableFuture<Integer> future =
    CompletableFuture.supplyAsync(() -> 10)
        .handle((result, error) -> {
            if (error != null) {
                return -1;
            }
            return result * 2;
        });
```

### whenComplete()

Performs an action after completion without replacing the result through its callback.

## 10. thenApply() vs thenCompose()

| thenApply() | thenCompose() |
|---|---|
| Transforms a result | Chains another asynchronous stage |
| Function returns a value | Function returns CompletionStage |
| Can produce nested stages if function returns a future | Flattens the returned stage |

## 11. thenCombine() vs thenCompose()

- `thenCombine()` combines two independent results.
- `thenCompose()` chains a dependent asynchronous operation.

## 12. Important Exam Points

- CompletableFuture supports asynchronous programming.
- `supplyAsync()` returns a result.
- `runAsync()` does not return a result.
- `thenApply()` transforms a result.
- `thenAccept()` consumes a result.
- `thenRun()` executes an action without receiving the result.
- `thenCompose()` chains asynchronous stages.
- `thenCombine()` combines two stages.
- `allOf()` waits for all supplied futures.
- `anyOf()` completes when any supplied future completes.
- `exceptionally()` handles exceptional completion.
- `join()` waits for completion and may throw an unchecked CompletionException.
"""
        ,
        "related": (
            ("Concurrency Utilities", "concurrency_utilities"),
            ("Functional Interfaces", "functional_interfaces"),
            ("Lambda Expressions", "lambda_expressions"),
            ("Multithreading", "multithreading"),
        ),
    }
}
