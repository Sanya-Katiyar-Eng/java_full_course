
NOTES = {
    "scope": {
        "title": "Variable Scope",
        "unit": "Unit I — Java Fundamentals",
        "sections": [
            {
                "heading": "1. What is Variable Scope?",
                "body": """
Variable scope defines the region of a Java program where a variable can be accessed or used.

In simple words, scope tells us:

- Where a variable is declared.
- Where it can be accessed.
- How long it remains available according to its declaration and execution context.

A variable declared inside a method generally cannot be accessed directly outside that method.
"""
            },
            {
                "heading": "2. Types of Variable Scope in Java",
                "body": """
Java variables are commonly classified by where they are declared:

1. **Local Variables:** Declared inside a method, constructor or block.
2. **Instance Variables:** Declared inside a class but outside methods, constructors and blocks, without the `static` keyword.
3. **Static Variables:** Declared inside a class using the `static` keyword. They belong to the class.
4. **Parameter Variables:** Declared in a method or constructor parameter list. They are available inside that method or constructor.
"""
            },
            {
                "heading": "3. Local Variable Scope",
                "body": """
A local variable is declared inside a method, constructor or a block.

Important points:

- It can be accessed only within its declared method or block.
- It must be initialized before use.
- It does not receive an automatic default value.
- Its scope ends when its enclosing block or method ends.

Example: `int age = 20;` declared inside `main()` is a local variable.
"""
            },
            {
                "heading": "4. Instance Variable Scope",
                "body": """
An instance variable is declared inside a class but outside all methods and constructors, without `static`.

Important points:

- Every object gets its own copy.
- It can be accessed through an object, subject to access modifiers.
- It receives a default value if not explicitly initialized.
- It exists as part of the object.

For example, `int marks;` declared in a class is an instance variable.
"""
            },
            {
                "heading": "5. Static Variable Scope",
                "body": """
A static variable is declared using the `static` keyword inside a class.

Important points:

- It belongs to the class rather than an individual object.
- A single shared copy exists for the class.
- It can be accessed using the class name.
- It receives a default value if not explicitly initialized.

Example: `static int count;`
"""
            },
            {
                "heading": "6. Block Scope",
                "body": """
A block is a group of statements enclosed in curly braces `{ }`.

A variable declared inside a block can be accessed only inside that block and its nested blocks.

Example:

```java
if (true) {
    int number = 10;
    System.out.println(number);
}

// number cannot be accessed here.
```

The variable `number` is limited to the `if` block.
"""
            },
            {
                "heading": "7. Variable Scope and Lifetime",
                "body": """
Scope and lifetime are related but different concepts.

- **Scope:** The part of the source code where a variable can be accessed.
- **Lifetime:** The period during program execution for which the variable exists.

A local variable is associated with method or block execution. An instance variable is associated with an object's lifetime. A static variable is associated with the class being loaded and its class lifecycle.
"""
            },
            {
                "heading": "8. Variable Shadowing",
                "body": """
Variable shadowing occurs when a variable declared in an inner scope has the same name as a variable in an outer scope.

In Java, a local variable or parameter can shadow an instance variable. The `this` keyword can be used to refer to the current object's instance variable.

Example:

```java
class Student {
    int marks = 80;

    void show(int marks) {
        System.out.println(marks);      // Parameter
        System.out.println(this.marks); // Instance variable
    }
}
```
"""
            },
            {
                "heading": "9. Default Values",
                "body": """
Instance and static variables receive default values when they are not explicitly initialized.

| Data type | Default value |
|---|---|
| byte, short, int, long | 0 |
| float, double | 0.0 |
| char | '\\u0000' |
| boolean | false |
| Reference types | null |

Local variables do not receive default values. They must be initialized before use.
"""
            },
            {
                "heading": "10. Important Exam Differences",
                "body": """
| Feature | Local | Instance | Static |
|---|---|---|---|
| Declaration | Inside method/block | Inside class | Inside class with `static` |
| Belongs to | Block/method execution | Object | Class |
| Default value | No | Yes | Yes |
| Access | Within declared scope | Through object/current instance | Through class name |
| Copies | Each declaration/execution context | One per object | Shared class variable |
"""
            },
            {
                "heading": "11. Common Errors",
                "body": """
**Error 1: Using a local variable before initialization**

```java
int number;
System.out.println(number); // Compile-time error
```

**Error 2: Accessing a block variable outside its block**

```java
if (true) {
    int value = 10;
}
System.out.println(value); // Compile-time error
```

**Error 3: Accessing an instance variable directly from a static method**

A non-static instance variable cannot be accessed directly from a static context. Create an object or use an appropriate static member instead.
"""
            }
        ],
        "code": """class ScopeDemo {
    int instanceValue = 100;
    static int staticValue = 200;

    void display(int parameterValue) {
        int localValue = 10;

        System.out.println("Local: " + localValue);
        System.out.println("Parameter: " + parameterValue);
        System.out.println("Instance: " + instanceValue);
        System.out.println("Static: " + staticValue);

        if (true) {
            int blockValue = 50;
            System.out.println("Block: " + blockValue);
        }
    }

    public static void main(String[] args) {
        ScopeDemo obj = new ScopeDemo();
        obj.display(25);
    }
}""",
        "output": """Local: 10
Parameter: 25
Instance: 100
Static: 200
Block: 50""",
        "diagram": """digraph Scope {
    graph [rankdir=TB, bgcolor="transparent"];
    node [shape=box, style="rounded,filled", fillcolor="#263449", fontcolor="white", color="#7C9CCB"];
    edge [color="#9CA3AF"];

    A [label="Java Class"];
    B [label="Static Variable"];
    C [label="Object"];
    D [label="Instance Variable"];
    E [label="Method"];
    F [label="Parameter"];
    G [label="Local Variable"];
    H [label="Inner Block"];
    I [label="Block Variable"];

    A -> B;
    A -> C;
    C -> D;
    C -> E;
    E -> F;
    E -> G;
    E -> H;
    H -> I;
}""",
        "related": [
            ("Variables, Constants and Literals", "variables"),
            ("Data Types", "data_types"),
            ("Type Conversion and Casting", "type_conversion"),
            ("Classes in Java", "classes")
        ],
        "exam_points": [
            "Scope defines where a variable can be accessed.",
            "Local variables must be initialized before use.",
            "Instance variables belong to objects.",
            "Static variables belong to the class.",
            "Local variables do not receive default values.",
            "The this keyword refers to the current object.",
            "A variable declared inside a block cannot be accessed outside that block.",
            "Scope and lifetime are not the same."
        ]
    }
}
