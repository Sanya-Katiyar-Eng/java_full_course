
NOTES = {
    "methods": {
        "title": "Methods in Java",
        "unit": "Unit II — Object-Oriented Programming",
        "sections": [
            {
                "heading": "1. What is a Method?",
                "body": """
A **method** is a block of code that performs a particular task. It defines the behaviour of a class or object.

Methods help us:

- Reuse code.
- Divide a large program into smaller parts.
- Improve readability.
- Reduce code repetition.
- Make testing and debugging easier.

Example: A Calculator class may contain add(), subtract() and multiply() methods.
"""
            },
            {
                "heading": "2. Method Syntax",
                "body": """
General syntax:

```java
accessModifier returnType methodName(parameters) {
    // Method body
    return value;
}
```

Example:

```java
public int add(int a, int b) {
    return a + b;
}
```

Components:

- Access modifier: Controls accessibility.
- Return type: Specifies the type of value returned.
- Method name: Identifier of the method.
- Parameters: Inputs accepted by the method.
- Method body: Statements that perform the task.
"""
            },
            {
                "heading": "3. Method Declaration and Definition",
                "body": """
A method declaration specifies the method's name, return type and parameters.

In Java, the method body is normally included in the method definition.

```java
int square(int number) {
    return number * number;
}
```

For abstract methods and interface methods without a body, the declaration ends with a semicolon.

```java
abstract int calculate();
```
"""
            },
            {
                "heading": "4. Calling a Method",
                "body": """
A method is executed when it is called.

For an instance method:

```java
Calculator c = new Calculator();
int result = c.add(10, 20);
```

For a static method:

```java
int result = Math.max(10, 20);
```

Instance methods are called through an object reference. Static methods can be called through the class name.
"""
            },
            {
                "heading": "5. Parameters and Arguments",
                "body": """
**Parameters** are variables declared in the method definition.

**Arguments** are actual values supplied during the method call.

```java
int add(int a, int b) {
    return a + b;
}

add(10, 20);
```

Here, a and b are parameters, while 10 and 20 are arguments.

Java requires compatible argument types and the correct number of arguments, subject to applicable conversions and varargs rules.
"""
            },
            {
                "heading": "6. Return Type",
                "body": """
The return type specifies what type of value a method sends back to its caller.

Example:

```java
int getAge() {
    return 20;
}
```

A method with a non-void return type must return a compatible value on every path that completes normally.

A method declared `void` does not return a value.

```java
void display() {
    System.out.println("Hello");
}
```
"""
            },
            {
                "heading": "7. The void Keyword",
                "body": """
`void` indicates that a method does not return a value.

Example:

```java
void greet() {
    System.out.println("Welcome");
}
```

A void method can use `return;` to end its execution early, but cannot return a value.

```java
void check(int age) {
    if (age < 18) {
        return;
    }

    System.out.println("Eligible");
}
```
"""
            },
            {
                "heading": "8. Instance and Static Methods",
                "body": """
**Instance method:**

- Belongs to an object.
- Can directly access instance and static members subject to access rules.
- Usually called through an object reference.

**Static method:**

- Belongs to the class.
- Can directly access static members.
- Cannot directly access instance members without an object reference.
- Can be called using the class name.

Example:

```java
class Demo {
    int number = 10;
    static int count = 5;

    void show() {
        System.out.println(number);
        System.out.println(count);
    }

    static void display() {
        System.out.println(count);
    }
}
```
"""
            },
            {
                "heading": "9. Method Overloading",
                "body": """
Method overloading means defining multiple methods with the same name but different parameter lists in the same class or applicable inherited context.

Methods can differ by:

- Number of parameters.
- Parameter types.
- Order of parameter types.

Changing only the return type does not create a valid overload.

The compiler selects an applicable method based on the arguments supplied. Detailed rules are covered in the Method Overloading chapter.
"""
            },
            {
                "heading": "10. Method Signature",
                "body": """
In Java, a method signature consists of:

- Method name.
- Parameter types in order.

The return type and parameter variable names are not part of the method signature.

Example:

```java
int add(int a, int b)
```

Its method signature is `add(int, int)`.

Methods cannot be overloaded merely by changing the return type.
"""
            },
            {
                "heading": "11. Pass-by-Value in Java",
                "body": """
Java is always pass-by-value.

When a primitive variable is passed, its value is copied.

When an object reference is passed, the reference value is copied. Both references can refer to the same object, so changes to that object's mutable state may be visible to the caller.

Reassigning the copied reference inside the method does not reassign the caller's reference.

Example:

```java
static void change(int x) {
    x = 100;
}
```

The caller's primitive variable remains unchanged.
"""
            },
            {
                "heading": "12. Recursion",
                "body": """
Recursion occurs when a method calls itself directly or indirectly.

A recursive method needs:

1. A base condition to stop recursion.
2. A recursive call that moves towards the base condition.

Example: Factorial

```java
static int factorial(int n) {
    if (n <= 1) {
        return 1;
    }

    return n * factorial(n - 1);
}
```

Without a suitable base condition, recursion may continue until a StackOverflowError occurs.
"""
            },
            {
                "heading": "13. Variable Arguments (Varargs)",
                "body": """
Varargs allow a method to accept zero or more arguments of a specified type.

Syntax:

```java
returnType methodName(dataType... variableName)
```

Example:

```java
static int sum(int... numbers) {
    int total = 0;

    for (int n : numbers) {
        total += n;
    }

    return total;
}
```

Calls:

```java
sum();
sum(10);
sum(10, 20, 30);
```

A method can have only one varargs parameter, and it must be the last parameter.
"""
            },
            {
                "heading": "14. Command-Line Arguments",
                "body": """
The main method commonly receives command-line arguments through a String array.

```java
public static void main(String[] args) {
    System.out.println(args.length);
}
```

Values supplied when launching the program are stored in args as strings.

Example:

```bash
java Main Aman 20
```

Here, args[0] is "Aman" and args[1] is "20".
"""
            },
            {
                "heading": "15. Method Overloading vs Method Overriding",
                "body": """
| Overloading | Overriding |
|---|---|
| Same method name, different parameters | Subclass provides a new implementation of an inherited instance method |
| Usually resolved at compile time | Runtime dispatch for overridden instance methods |
| Can occur in the same class | Requires inheritance |
| Return type alone cannot distinguish overloads | Return type must be compatible |
| Static methods can be overloaded | Static methods are hidden, not overridden |
"""
            },
            {
                "heading": "16. Common Errors",
                "body": """
- Calling an instance method without a valid object in a static context.
- Returning a value of an incompatible type.
- Missing a return statement on a required execution path.
- Calling a method with incompatible arguments.
- Creating infinite recursion without a proper base condition.
- Attempting to overload methods using only different return types.
- Declaring a varargs parameter before another ordinary parameter.
"""
            }
        ],
        "code": """class Calculator {
    int add(int a, int b) {
        return a + b;
    }

    int square(int number) {
        return number * number;
    }

    void displayResult(int result) {
        System.out.println("Result: " + result);
    }

    static int factorial(int n) {
        if (n <= 1) {
            return 1;
        }
        return n * factorial(n - 1);
    }

    static int sum(int... numbers) {
        int total = 0;

        for (int number : numbers) {
            total += number;
        }

        return total;
    }
}

public class Main {
    public static void main(String[] args) {
        Calculator c = new Calculator();

        int result = c.add(10, 20);
        c.displayResult(result);

        System.out.println("Square: " + c.square(5));
        System.out.println("Factorial: " + Calculator.factorial(5));
        System.out.println("Varargs Sum: " + Calculator.sum(10, 20, 30));
    }
}""",
        "output": """Result: 30
Square: 25
Factorial: 120
Varargs Sum: 60""",
        "diagram": """digraph Methods {
    graph [rankdir=TB, bgcolor="transparent"];
    node [shape=box, style="rounded,filled", fillcolor="#263449", fontcolor="white", color="#7C9CCB"];
    edge [color="#9CA3AF"];

    A [label="main()"];
    B [label="add(10, 20)"];
    C [label="square(5)"];
    D [label="factorial(5)"];
    E [label="sum(10, 20, 30)"];
    F [label="Return values"];

    A -> B;
    A -> C;
    A -> D;
    A -> E;
    B -> F;
    C -> F;
    D -> F;
    E -> F;
}""",
        "related": [
            ("Classes in Java", "classes"),
            ("Objects in Java", "objects"),
            ("Method Overloading", "method_overloading"),
            ("Constructors", "constructors"),
            ("Static Members", "static_members")
        ],
        "exam_points": [
            "A method performs a specific task.",
            "Parameters are declared in a method definition.",
            "Arguments are supplied during a method call.",
            "void methods do not return a value.",
            "A method signature includes its name and parameter types.",
            "Return type alone cannot distinguish overloaded methods.",
            "Java is always pass-by-value.",
            "Recursion requires a suitable base condition.",
            "Varargs use three dots.",
            "Only one varargs parameter is allowed and it must be last.",
            "Static methods belong to the class.",
            "Command-line arguments are received as strings."
        ]
    }
}
