
NOTES = {
    "throw_throws_finally": {
        "title": "throw, throws and finally in Java",
        "unit": "Unit III - Advanced Java",
        "sections": [
            {
                "heading": "1. throw Keyword",
                "body": '''
The `throw` keyword is used to explicitly throw an exception from a method or block of code.

**Syntax:**

```java
throw new ExceptionType("message");
```

**Example:**

```java
public class Main {
    public static void main(String[] args) {
        int age = 15;

        if (age < 18) {
            throw new ArithmeticException("Not eligible");
        }

        System.out.println("Eligible");
    }
}
```

The `throw` statement transfers control to the nearest matching exception handler. If no handler is found, the exception propagates up the call stack.
'''
            },
            {
                "heading": "2. throws Keyword",
                "body": '''
The `throws` keyword is used in a method declaration to indicate that the method may pass one or more exceptions to its caller.

**Syntax:**

```java
returnType methodName() throws ExceptionType {
    // method body
}
```

**Example:**

```java
import java.io.*;

public class Main {

    static void readFile() throws IOException {
        FileReader file = new FileReader("data.txt");
        file.close();
    }

    public static void main(String[] args) {
        try {
            readFile();
        }
        catch (IOException e) {
            System.out.println("File error");
        }
    }
}
```

The caller is responsible for handling or further declaring the checked exception.
'''
            },
            {
                "heading": "3. Difference Between throw and throws",
                "body": '''
| throw | throws |
|---|---|
| Used to explicitly throw an exception | Declares possible exceptions |
| Used inside a method or block | Used in method declaration |
| Followed by an exception object | Followed by exception class names |
| Throws one exception object at a time | Can declare multiple exception types |
| Transfers control to exception handling | Passes exception responsibility to caller |

**Exam tip:** `throw` is used to throw an exception; `throws` is used to declare it.
'''
            },
            {
                "heading": "4. finally Block",
                "body": '''
The `finally` block contains code that is generally executed after the try-catch construct, whether an exception occurs or not.

It is commonly used for cleanup operations such as closing files and releasing resources.

**Syntax:**

```java
try {
    // risky code
}
catch (Exception e) {
    // handling
}
finally {
    // cleanup code
}
```

**Example:**

```java
public class Main {
    public static void main(String[] args) {
        try {
            int result = 10 / 2;
            System.out.println(result);
        }
        catch (Exception e) {
            System.out.println("Error");
        }
        finally {
            System.out.println("Finally executed");
        }
    }
}
```

**Output:**

```text
5
Finally executed
```

The finally block may not execute if the JVM terminates abruptly, for example through `System.exit()`.
'''
            },
            {
                "heading": "5. try-finally Without catch",
                "body": '''
Java allows a try block followed directly by a finally block without a catch block.

**Example:**

```java
try {
    System.out.println("Inside try");
}
finally {
    System.out.println("Inside finally");
}
```

This is useful when cleanup must be performed while allowing an exception to propagate to the caller.
'''
            },
            {
                "heading": "6. Try-with-Resources",
                "body": '''
Try-with-resources was introduced in Java 7.

It automatically closes resources that implement `AutoCloseable` when the try block finishes.

It is commonly used with:
- FileInputStream
- FileOutputStream
- BufferedReader
- Scanner
- Database resources

**Example:**

```java
import java.io.*;

public class Main {
    public static void main(String[] args) {

        try (FileReader reader = new FileReader("data.txt")) {
            int data = reader.read();
            System.out.println((char) data);
        }
        catch (IOException e) {
            System.out.println("File error");
        }
    }
}
```

The resource is automatically closed after the try block, even when an exception occurs.

**Exam point:** Try-with-resources requires a resource implementing `AutoCloseable` or `Closeable`.
'''
            },
            {
                "heading": "7. Exception Propagation",
                "body": '''
Exception propagation means passing an exception from the method where it occurs to its calling methods until a suitable handler is found.

If a method does not handle an exception, the exception moves up the call stack.

**Example:**

```java
public class Main {

    static void method1() {
        int result = 10 / 0;
    }

    static void method2() {
        method1();
    }

    public static void main(String[] args) {
        try {
            method2();
        }
        catch (ArithmeticException e) {
            System.out.println("Exception handled in main");
        }
    }
}
```

Here, the exception occurs in `method1()`, passes through `method2()`, and is handled in `main()`.
'''
            }
        ],
        "code": '''public class Main {

    static void checkAge(int age) {
        if (age < 18) {
            throw new IllegalArgumentException("Age must be 18 or above");
        }
        System.out.println("Eligible");
    }

    public static void main(String[] args) {
        try {
            checkAge(16);
        }
        catch (IllegalArgumentException e) {
            System.out.println(e.getMessage());
        }
        finally {
            System.out.println("Execution completed");
        }
    }
}''',
        "output": '''Age must be 18 or above
Execution completed''',
        "related": [
            ("Exception Handling", "exception_handling")
        ],
        "exam_points": [
            "throw explicitly throws an exception.",
            "throws declares exceptions in a method signature.",
            "throw is followed by an exception object.",
            "throws is followed by exception class names.",
            "finally generally executes whether an exception occurs or not.",
            "A try block can be followed by finally without catch.",
            "Try-with-resources was introduced in Java 7.",
            "Try-with-resources automatically closes AutoCloseable resources.",
            "Exception propagation follows the call stack.",
            "System.exit() can prevent normal execution of finally."
        ]
    }
}
