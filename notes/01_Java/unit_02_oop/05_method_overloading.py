
NOTES = {
    "method_overloading": {
        "title": "Method Overloading in Java",
        "unit": "Unit II — Object-Oriented Programming",
        "sections": [
            {
                "heading": "1. What is Method Overloading?",
                "body": """
Method overloading is an OOP feature in which multiple methods have the same name but different parameter lists.

It allows one method name to perform similar operations with different kinds or numbers of inputs.

Example:

```java
class Calculator {
    int add(int a, int b) {
        return a + b;
    }

    int add(int a, int b, int c) {
        return a + b + c;
    }
}
```

Both methods are named add, but their parameter lists differ.
"""
            },
            {
                "heading": "2. Why is Method Overloading Used?",
                "body": """
Method overloading improves:

- Readability.
- Code reusability.
- Consistency of method names.
- Flexibility in accepting different inputs.

Instead of using addTwoNumbers(), addThreeNumbers() and addDecimals(), we can overload the method name add().
"""
            },
            {
                "heading": "3. Ways to Overload a Method",
                "body": """
Methods can be overloaded by changing their parameter lists.

**A. Different number of parameters**

```java
void display(int a) { }

void display(int a, int b) { }
```

**B. Different parameter data types**

```java
void show(int a) { }

void show(double a) { }
```

**C. Different order of parameter types**

```java
void print(int a, String b) { }

void print(String a, int b) { }
```

The parameter types and their order form part of the method signature.
"""
            },
            {
                "heading": "4. Method Overloading and Return Type",
                "body": """
Changing only the return type does not create a valid overloaded method.

Invalid example:

```java
int calculate(int a) {
    return a;
}

double calculate(int a) {
    return a;
}
```

Both declarations have the same method signature: calculate(int).

The compiler cannot choose a method using only the expected return type in an ordinary overloaded method invocation.
"""
            },
            {
                "heading": "5. Compile-Time Polymorphism",
                "body": """
Method overloading is commonly called **compile-time polymorphism** or static polymorphism.

The compiler determines which overloaded method is applicable based on the arguments and the method invocation rules.

Example:

```java
void show(int a) { }
void show(String a) { }

show(10);
show("Java");
```

The first call selects show(int), and the second selects show(String).
"""
            },
            {
                "heading": "6. Automatic Type Promotion During Overloading",
                "body": """
Java may widen a primitive argument when searching for an applicable overloaded method.

A common widening order is:

```text
byte -> short -> int -> long -> float -> double
```

For example:

```java
class Demo {
    void show(long value) {
        System.out.println("long");
    }

    void show(double value) {
        System.out.println("double");
    }

    public static void main(String[] args) {
        Demo d = new Demo();
        d.show(10);
    }
}
```

Output:

```text
long
```

The int argument can widen to long, which is preferred over widening to double in this example.
"""
            },
            {
                "heading": "7. Overloading and Type Conversion",
                "body": """
The compiler selects the most specific applicable method according to Java's method invocation rules.

For example:

```java
void display(int x) {
    System.out.println("int");
}

void display(double x) {
    System.out.println("double");
}
```

Calling display(5) selects the int version because the argument is already an int.

Calling display(5.5) selects the double version.
"""
            },
            {
                "heading": "8. Ambiguity in Method Overloading",
                "body": """
Ambiguity occurs when the compiler cannot select one most specific applicable overloaded method.

Example:

```java
void show(String a) { }

void show(StringBuilder a) { }

// show(null); // Ambiguous
```

The null literal can be passed to either unrelated reference type, so neither method is more specific.

The call can be resolved by explicitly casting:

```java
show((String) null);
```
"""
            },
            {
                "heading": "9. Overloading with Different Access Modifiers",
                "body": """
Overloaded methods may have different access modifiers if their signatures are different.

```java
public void display(int a) {
    System.out.println(a);
}

private void display(String a) {
    System.out.println(a);
}
```

Access modifiers do not form part of the method signature. They control whether a method is accessible at a particular call site.
"""
            },
            {
                "heading": "10. Static Method Overloading",
                "body": """
Static methods can also be overloaded.

```java
class Demo {
    static void show(int a) {
        System.out.println(a);
    }

    static void show(String a) {
        System.out.println(a);
    }
}
```

Both methods are static and have different parameter types. This is valid overloading.
"""
            },
            {
                "heading": "11. Constructor Overloading",
                "body": """
Constructors can also be overloaded by providing different parameter lists.

```java
class Student {
    Student() {
        System.out.println("Default constructor");
    }

    Student(String name) {
        System.out.println(name);
    }
}
```

Constructor overloading allows objects to be initialized in different ways.

Detailed constructor concepts are covered in the Constructors chapter.
"""
            },
            {
                "heading": "12. Method Overloading vs Method Overriding",
                "body": """
| Method Overloading | Method Overriding |
|---|---|
| Same method name with different parameters | Same inherited instance method signature with a compatible implementation |
| Can occur in one class | Occurs in a subclass |
| Compile-time selection | Runtime dispatch for instance methods |
| Inheritance is not required | Inheritance is required |
| Return type alone cannot distinguish overloads | Covariant return types are permitted |
| Static methods can be overloaded | Static methods are hidden, not overridden |
"""
            },
            {
                "heading": "13. Important Overloading Rules",
                "body": """
- Overloaded methods must have different parameter lists.
- Changing only parameter variable names is insufficient.
- Changing only the return type is insufficient.
- Parameter order can be changed.
- Static methods can be overloaded.
- Access modifiers can differ.
- Constructors can be overloaded.
- Automatic type widening may be used during method selection.
- Unrelated reference-type overloads can cause ambiguity when null is supplied.
"""
            },
            {
                "heading": "14. Common Exam Traps",
                "body": """
**Question:** Can two methods have the same name and same parameters but different return types?

Answer: No, they cannot be declared as separate overloaded methods.

**Question:** Is method overloading possible without inheritance?

Answer: Yes.

**Question:** Can static methods be overloaded?

Answer: Yes.

**Question:** Is method overloading runtime polymorphism?

Answer: No. It is compile-time polymorphism.

**Question:** Can constructors be overloaded?

Answer: Yes.
"""
            }
        ],
        "code": """class Calculator {
    int add(int a, int b) {
        return a + b;
    }

    int add(int a, int b, int c) {
        return a + b + c;
    }

    double add(double a, double b) {
        return a + b;
    }

    void display(String message) {
        System.out.println(message);
    }

    void display(int number) {
        System.out.println(number);
    }
}

public class Main {
    public static void main(String[] args) {
        Calculator c = new Calculator();

        System.out.println(c.add(10, 20));
        System.out.println(c.add(10, 20, 30));
        System.out.println(c.add(5.5, 4.5));

        c.display("Java");
        c.display(100);
    }
}""",
        "output": """30
60
10.0
Java
100""",
        "diagram": """digraph Overloading {
    graph [rankdir=TB, bgcolor="transparent"];
    node [shape=box, style="rounded,filled", fillcolor="#263449", fontcolor="white", color="#7C9CCB"];
    edge [color="#9CA3AF"];

    A [label="Method name: add()"];
    B [label="add(int, int)"];
    C [label="add(int, int, int)"];
    D [label="add(double, double)"];
    E [label="Compiler selects applicable overload"];

    A -> B;
    A -> C;
    A -> D;
    B -> E;
    C -> E;
    D -> E;
}""",
        "related": [
            ("Methods in Java", "methods"),
            ("Constructors", "constructors"),
            ("Introduction to Object-Oriented Programming", "oop_intro"),
            ("Classes in Java", "classes")
        ],
        "exam_points": [
            "Method overloading is compile-time polymorphism.",
            "Overloaded methods have the same name but different parameter lists.",
            "Changing only the return type is not overloading.",
            "Changing parameter count is valid overloading.",
            "Changing parameter types is valid overloading.",
            "Changing the order of parameter types can create an overload.",
            "Static methods can be overloaded.",
            "Constructors can be overloaded.",
            "Primitive widening may be applied during method selection.",
            "Calling unrelated reference-type overloads with null can be ambiguous.",
            "Inheritance is not required for method overloading."
        ]
    }
}
