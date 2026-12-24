
NOTES = {
    "anonymous_classes_and_lambdas": {
        "title": "Anonymous Classes and Lambda Expressions",
        "content": [
            {
                "heading": "1. Anonymous Class",
                "text": """
An anonymous class is a class without a name that is declared and instantiated in a single expression.

It can extend a class or implement an interface.

It is useful when an implementation is required only once.

See Nested Classes for the basic anonymous class example.
"""
            },
            {
                "heading": "2. Anonymous Class with Runnable",
                "text": """
Example:

public class Main {
    public static void main(String[] args) {
        Runnable task = new Runnable() {
            public void run() {
                System.out.println("Task running");
            }
        };

        Thread t = new Thread(task);
        t.start();
    }
}

The anonymous class provides the implementation of Runnable.
"""
            },
            {
                "heading": "3. Lambda Alternative",
                "text": """
A lambda expression provides a shorter way to implement a functional interface.

Example:

public class Main {
    public static void main(String[] args) {
        Runnable task = () -> {
            System.out.println("Task running");
        };

        Thread t = new Thread(task);
        t.start();
    }
}

Lambda expressions are particularly useful for functional interfaces.
"""
            },
            {
                "heading": "4. Anonymous Class vs Lambda",
                "text": """
Anonymous class:
- Creates an unnamed class implementation.
- Can implement an interface or extend a class.
- Has its own this reference.
- Can declare additional fields and methods.

Lambda:
- Provides an implementation of a functional interface.
- Does not create a new this scope.
- Uses the surrounding this reference.
- Cannot independently declare additional instance fields.
"""
            },
            {
                "heading": "5. When to Use",
                "text": """
Use an anonymous class when:
- You need to extend a class for one-time use.
- You need multiple methods or additional state.
- You need a separate this reference.

Use a lambda when:
- You implement a functional interface.
- The behavior is short and clear.
- You want concise callback or event-handling code.
"""
            },
            {
                "heading": "6. Important Exam Points",
                "text": """
- Lambda expressions were introduced in Java 8.
- A lambda can implement a functional interface.
- Anonymous classes can implement interfaces and extend classes.
- Anonymous classes have their own this reference.
- Lambda expressions use the enclosing this reference.
- A functional interface has exactly one abstract method.
"""
            }
        ],
        "related": (
            ("Nested Classes", "nested_classes"),
            ("Lambda Expressions", "lambda_expressions"),
            ("Functional Interfaces", "functional_interfaces"),
            ("Multithreading", "multithreading")
        )
    }
}
