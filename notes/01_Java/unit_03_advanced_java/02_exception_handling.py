
NOTES = {
    "exception_handling": {
        "title": "Exception Handling in Java",
        "unit": "Unit III - Advanced Java",
        "sections": [
            {
                "heading": "1. Introduction to Exception",
                "body": '''
An **exception** is an unwanted or unexpected event that occurs during program execution and interrupts the normal flow of instructions.

Exception handling is a mechanism used to detect and handle runtime problems so that a program can continue or terminate gracefully.

**Examples:**
- Dividing a number by zero.
- Accessing an invalid array index.
- Opening a file that does not exist.
- Converting an invalid string into a number.

**Important:** An exception is an object in Java.
'''
            },
            {
                "heading": "2. Exception Hierarchy",
                "body": '''
All exceptions and errors are subclasses of the `Throwable` class.

The main hierarchy is:

```text
                 Object
                    |
                Throwable
                /       \\
             Error    Exception
                       /      \\
              Checked       RuntimeException
              Exceptions    (Unchecked)
```

**Throwable:** The parent class of all errors and exceptions.

**Error:** Represents serious problems generally beyond the control of an application, such as `OutOfMemoryError`.

**Exception:** Represents conditions that an application may handle.

**RuntimeException:** Represents unchecked exceptions such as `NullPointerException` and `ArithmeticException`.
'''
            },
            {
                "heading": "3. Types of Exceptions",
                "body": '''
Java exceptions are mainly divided into two categories.

**A. Checked Exceptions**

Checked exceptions are checked by the compiler at compile time.

The programmer must handle them using `try-catch` or declare them using `throws`.

Examples:
- IOException
- SQLException
- ClassNotFoundException
- InterruptedException
- FileNotFoundException

**B. Unchecked Exceptions**

Unchecked exceptions are not checked by the compiler at compile time. They generally occur during runtime.

Examples:
- ArithmeticException
- NullPointerException
- ArrayIndexOutOfBoundsException
- NumberFormatException
- ClassCastException

**Exam point:** Checked exceptions are subclasses of Exception excluding RuntimeException and its subclasses.
'''
            },
            {
                "heading": "4. try and catch Blocks",
                "body": '''
The `try` block contains code that may generate an exception.

The `catch` block handles the exception generated inside the try block.

**Syntax:**

```java
try {
    // risky code
}
catch (ExceptionType e) {
    // handling code
}
```

**Example:**

```java
public class Main {
    public static void main(String[] args) {
        try {
            int result = 10 / 0;
            System.out.println(result);
        }
        catch (ArithmeticException e) {
            System.out.println("Cannot divide by zero");
        }

        System.out.println("Program continues");
    }
}
```

**Output:**

```text
Cannot divide by zero
Program continues
```
'''
            },
            {
                "heading": "5. Multiple catch Blocks",
                "body": '''
A single try block can be followed by multiple catch blocks to handle different types of exceptions.

**Example:**

```java
try {
    int[] arr = {10, 20, 30};
    System.out.println(arr[5]);
}
catch (ArithmeticException e) {
    System.out.println("Arithmetic error");
}
catch (ArrayIndexOutOfBoundsException e) {
    System.out.println("Invalid array index");
}
catch (Exception e) {
    System.out.println("General exception");
}
```

**Important rules:**
- Only one matching catch block executes for a particular exception.
- More specific exception classes must appear before general exception classes.
- `Exception` should generally be placed after its subclasses.
'''
            },
            {
                "heading": "6. Nested try Blocks",
                "body": '''
A try block inside another try block is called a nested try block.

It is useful when different sections of a program need separate exception handling.

**Example:**

```java
try {
    try {
        int result = 10 / 0;
    }
    catch (ArithmeticException e) {
        System.out.println("Inner catch");
    }
}
catch (Exception e) {
    System.out.println("Outer catch");
}
```

The inner catch handles the exception generated inside the inner try block.
'''
            },
            {
                "heading": "7. Multi-Catch Block",
                "body": '''
Java 7 introduced the multi-catch feature.

It allows multiple exception types to be handled by a single catch block using the pipe symbol `|`.

**Example:**

```java
try {
    int number = Integer.parseInt("abc");
}
catch (NumberFormatException | ArithmeticException e) {
    System.out.println("Exception occurred");
}
```

**Important:** The exception types in a multi-catch block must not be related through inheritance.
'''
            }
        ],
        "code": '''public class Main {
    public static void main(String[] args) {

        int[] numbers = {10, 20, 30};

        try {
            int result = 10 / 0;
            System.out.println(result);

            System.out.println(numbers[5]);
        }
        catch (ArithmeticException e) {
            System.out.println("Arithmetic Exception");
        }
        catch (ArrayIndexOutOfBoundsException e) {
            System.out.println("Array Index Exception");
        }
        catch (Exception e) {
            System.out.println("General Exception");
        }

        System.out.println("Program completed");
    }
}''',
        "output": '''Arithmetic Exception
Program completed''',
        "related": [
            ("Interfaces in Java", "interfaces")
        ],
        "exam_points": [
            "Throwable is the superclass of Error and Exception.",
            "Checked exceptions are checked at compile time.",
            "Unchecked exceptions are subclasses of RuntimeException.",
            "ArithmeticException is an unchecked exception.",
            "IOException is a checked exception.",
            "try must be followed by catch, finally, or both.",
            "Multiple catch blocks can be used with one try block.",
            "Specific catch blocks must appear before general catch blocks.",
            "Only one matching catch block executes.",
            "Multi-catch was introduced in Java 7."
        ]
    }
}
