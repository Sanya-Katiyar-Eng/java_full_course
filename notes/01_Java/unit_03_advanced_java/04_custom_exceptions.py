
NOTES = {
    "custom_exceptions": {
        "title": "User-Defined Exceptions in Java",
        "unit": "Unit III - Advanced Java",
        "sections": [
            {
                "heading": "1. Introduction to Custom Exceptions",
                "body": '''
A **custom exception** or user-defined exception is an exception created by the programmer to represent application-specific error conditions.

Java provides many built-in exceptions, but sometimes they are not sufficient to describe a particular application problem.

Examples:
- Invalid age
- Insufficient bank balance
- Invalid student marks
- Insufficient account funds

Custom exceptions make programs easier to understand and maintain.
'''
            },
            {
                "heading": "2. Creating a Checked Custom Exception",
                "body": '''
To create a checked custom exception, extend the `Exception` class.

**Example:**

```java
class InvalidAgeException extends Exception {

    InvalidAgeException(String message) {
        super(message);
    }
}
```

Here:
- `InvalidAgeException` is the custom exception class.
- `extends Exception` makes it a checked exception.
- `super(message)` passes the message to the parent Exception class.

The exception must be handled or declared using `throws`.
'''
            },
            {
                "heading": "3. Creating an Unchecked Custom Exception",
                "body": '''
To create an unchecked custom exception, extend `RuntimeException`.

**Example:**

```java
class InvalidMarksException extends RuntimeException {

    InvalidMarksException(String message) {
        super(message);
    }
}
```

This exception does not require compulsory handling or declaration using `throws`.

**Remember:**
- Extend `Exception` for a checked custom exception.
- Extend `RuntimeException` for an unchecked custom exception.
'''
            },
            {
                "heading": "4. Throwing a Custom Exception",
                "body": '''
A custom exception object can be thrown using the `throw` keyword.

**Complete example:**

```java
class InvalidAgeException extends Exception {

    InvalidAgeException(String message) {
        super(message);
    }
}

public class Main {

    static void validateAge(int age)
            throws InvalidAgeException {

        if (age < 18) {
            throw new InvalidAgeException(
                "Age must be 18 or above"
            );
        }

        System.out.println("Valid age");
    }

    public static void main(String[] args) {

        try {
            validateAge(16);
        }
        catch (InvalidAgeException e) {
            System.out.println(e.getMessage());
        }
    }
}
```

**Output:**

```text
Age must be 18 or above
```
'''
            },
            {
                "heading": "5. Advantages of Custom Exceptions",
                "body": '''
1. Represent application-specific errors.
2. Improve code readability.
3. Make debugging easier.
4. Separate business logic errors from general programming errors.
5. Allow meaningful error messages.
6. Help create structured exception handling.
'''
            },
            {
                "heading": "6. Checked vs Unchecked Custom Exceptions",
                "body": '''
| Feature | Checked Custom Exception | Unchecked Custom Exception |
|---|---|---|
| Parent class | Exception | RuntimeException |
| Compiler checking | Required | Not required |
| Handling | Must be caught or declared | Optional |
| Typical use | Recoverable conditions | Programming or validation errors |
| Example | InvalidAgeException | InvalidMarksException |

**Exam point:** The parent class selected while defining a custom exception determines whether it is checked or unchecked.
'''
            }
        ],
        "code": '''class InsufficientBalanceException extends Exception {

    InsufficientBalanceException(String message) {
        super(message);
    }
}

class BankAccount {

    private double balance = 5000;

    void withdraw(double amount)
            throws InsufficientBalanceException {

        if (amount > balance) {
            throw new InsufficientBalanceException(
                "Insufficient account balance"
            );
        }

        balance -= amount;
        System.out.println("Remaining balance: " + balance);
    }
}

public class Main {

    public static void main(String[] args) {

        BankAccount account = new BankAccount();

        try {
            account.withdraw(7000);
        }
        catch (InsufficientBalanceException e) {
            System.out.println(e.getMessage());
        }
    }
}''',
        "output": '''Insufficient account balance''',
        "related": [
            ("Exception Handling", "exception_handling"),
            ("throw, throws and finally", "throw_throws_finally")
        ],
        "exam_points": [
            "Custom exceptions are created by programmers.",
            "Extend Exception to create a checked custom exception.",
            "Extend RuntimeException to create an unchecked custom exception.",
            "The super() constructor passes a message to the parent exception.",
            "The throw keyword is used to throw a custom exception.",
            "Checked custom exceptions must be caught or declared.",
            "Unchecked custom exceptions do not require compulsory handling."
        ]
    }
}
