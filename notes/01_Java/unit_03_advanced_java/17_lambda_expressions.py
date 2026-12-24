
NOTES = {
    "lambda_expressions": {
        "title": "Lambda Expressions in Java",
        "sections": [
            {
                "heading": "1. Introduction to Lambda Expressions",
                "content": """
A lambda expression is an anonymous function introduced in Java 8.

It provides a concise way to implement a functional interface.

Main benefits:
- Reduces boilerplate code.
- Supports functional programming.
- Makes collection processing easier.
- Commonly used with streams and functional interfaces.

General syntax:

(parameters) -> expression

or

(parameters) -> {
    statements;
}
"""
            },
            {
                "heading": "2. Lambda Expression Syntax",
                "content": """
Examples:

1. No parameter:

```java
() -> System.out.println("Hello Java");
```

2. One parameter:

```java
x -> System.out.println(x);
```

3. Multiple parameters:

```java
(a, b) -> a + b;
```

4. Multiple statements:

```java
(a, b) -> {
    int result = a + b;
    return result;
};
```

When a lambda body contains multiple statements,
use braces. If a value must be returned, use return.
"""
            },
            {
                "heading": "3. Lambda Without Lambda Expression",
                "content": """
Before Java 8, anonymous inner classes were commonly used
to implement interfaces.

Example using an anonymous class:

```java
interface Message {
    void show();
}

class Main {
    public static void main(String[] args) {
        Message m = new Message() {
            public void show() {
                System.out.println("Hello");
            }
        };

        m.show();
    }
}
```

Using a lambda expression:

```java
interface Message {
    void show();
}

class Main {
    public static void main(String[] args) {
        Message m = () -> System.out.println("Hello");
        m.show();
    }
}
```

The lambda version is shorter and easier to read.
"""
            },
            {
                "heading": "4. Lambda with Parameters",
                "content": """
A lambda expression can accept one or multiple parameters.

Example:

```java
interface Calculator {
    int add(int a, int b);
}

class Main {
    public static void main(String[] args) {
        Calculator c = (a, b) -> a + b;

        System.out.println(c.add(10, 20));
    }
}
```

Output:
30

Parameter types can often be inferred from the target
functional interface.
"""
            },
            {
                "heading": "5. Lambda with Runnable",
                "content": """
Runnable is a functional interface, so it can be implemented
using a lambda expression.

Example:

```java
class Main {
    public static void main(String[] args) {
        Runnable task = () ->
            System.out.println("Thread is running");

        Thread t = new Thread(task);
        t.start();
    }
}
```

The lambda provides the implementation of run().
"""
            },
            {
                "heading": "6. Lambda with Collections",
                "content": """
Lambda expressions can simplify collection operations.

Example using forEach():

```java
import java.util.*;

class Main {
    public static void main(String[] args) {
        List<String> names = Arrays.asList(
            "Aman", "Riya", "Sanya"
        );

        names.forEach(name ->
            System.out.println(name)
        );
    }
}
```

Example using Comparator:

```java
import java.util.*;

class Main {
    public static void main(String[] args) {
        List<Integer> numbers =
            new ArrayList<>(Arrays.asList(40, 10, 30, 20));

        numbers.sort((a, b) -> a - b);

        System.out.println(numbers);
    }
}
```

For integer sorting, prefer Integer.compare(a, b)
to avoid possible arithmetic overflow.
"""
            },
            {
                "heading": "7. Variable Capture and Effectively Final",
                "content": """
A lambda expression can access local variables from its
enclosing scope if those variables are final or effectively final.

Effectively final means a variable is not reassigned after
initialization.

Example:

```java
class Main {
    public static void main(String[] args) {
        int value = 10;

        Runnable r = () ->
            System.out.println(value);

        r.run();
    }
}
```

The following is invalid because value is reassigned:

```java
int value = 10;

Runnable r = () -> System.out.println(value);

value = 20;
```
"""
            },
            {
                "heading": "8. Advantages and Limitations",
                "content": """
Advantages:
- Less code.
- Improves readability for simple operations.
- Supports functional programming.
- Works with Streams API.
- Simplifies event handling and collection processing.

Limitations:
- Can become difficult to read if overly complex.
- Requires a compatible target functional interface.
- Local variables captured from the enclosing scope must be
  final or effectively final.
- A lambda does not create a new independent this context;
  this refers to the enclosing object.
"""
            },
            {
                "heading": "9. Important Exam Points",
                "content": """
- Lambda expressions were introduced in Java 8.
- Symbol used: ->
- Lambda expressions implement functional interfaces.
- They can have zero, one, or multiple parameters.
- Runnable can be implemented using a lambda.
- Local captured variables must be final or effectively final.
- Lambda expressions support functional programming.
"""
            }
        ],
        "related": [
            ("Functional Interfaces", "functional_interfaces"),
            ("Collections Framework", "collections_framework"),
            ("Multithreading", "multithreading")
        ]
    }
}
