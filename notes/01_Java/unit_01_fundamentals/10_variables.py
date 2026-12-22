
NOTES = {
    "variables": {
        "title": "Variables, Constants, Literals and Variable Scope",
        "unit": "Unit I — Java Fundamentals",
        "sections": [
            {
                "heading": "1. What is a Variable?",
                "body": """
A variable is a named storage location used to hold a value that can be accessed or changed during program execution.

Syntax:

```java
dataType variableName = value;
```

Example:

```java
int age = 20;
double percentage = 90.5;
String name = "Sanya";
```

Components:
- `int`, `double`, `String`: data types.
- `age`, `percentage`, `name`: variable names.
- `20`, `90.5`, `"Sanya"`: assigned values.

See [Data Types](?note=data_types) for primitive and reference types.
"""
            },
            {
                "heading": "2. Declaration, Initialization and Assignment",
                "body": """
**Declaration:** Creating a variable by specifying its type and name.

```java
int number;
```

**Initialization:** Giving a variable its first value.

```java
number = 10;
```

**Declaration with initialization:**

```java
int marks = 90;
```

**Reassignment:** Changing the value after initialization.

```java
marks = 95;
```

A local variable must be definitely assigned before it is read.
"""
            },
            {
                "heading": "3. Rules for Naming Variables",
                "body": """
1. A variable name may contain letters, digits, underscore and dollar sign.
2. It cannot begin with a digit.
3. Spaces are not allowed.
4. Java identifiers are case-sensitive.
5. A Java keyword cannot be used as an ordinary variable name.
6. Meaningful names are recommended.

Valid:

```java
int age;
int studentMarks;
int total_Amount;
int value2;
```

Invalid:

```java
int 2value;
int student marks;
int class;
```

Java convention: use camelCase for variable names, such as `studentAge`.
"""
            },
            {
                "heading": "4. Types of Variables",
                "body": """
Java variables are commonly classified by where and how they are declared.

**A. Local Variable**

Declared inside a method, constructor or block.

```java
void display() {
    int number = 10;
    System.out.println(number);
}
```

- Accessible within its declared scope.
- No automatic default value.
- Must be definitely assigned before use.

**B. Instance Variable**

Declared inside a class but outside methods, constructors and blocks, without `static`.

```java
class Student {
    int age;
}
```

- Each object has its own instance field.
- Gets a default value if not explicitly initialized.
- Accessed through an object, subject to access control.

**C. Static Variable (Class Variable)**

Declared inside a class using `static`.

```java
class Student {
    static String college = "BBAU";
}
```

- Belongs to the class.
- One class variable is shared by instances of that class.
- Can be accessed using the class name, subject to access control.

The complete concept of static members will be studied in the OOP section.
"""
            },
            {
                "heading": "5. Variable Scope and Lifetime",
                "body": """
**Scope** means the region of a program where a variable can be accessed by its name.

**Lifetime** means how long the variable or its storage exists during execution.

These are related but different concepts.

**Local variable scope:**

```java
class Main {
    public static void main(String[] args) {
        int number = 10;

        if (number > 5) {
            int result = 20;
            System.out.println(result);
        }

        // result cannot be accessed here
        System.out.println(number);
    }
}
```

The variable `result` is limited to the if block.

**Instance variable scope:**

An instance field is accessible through the class's instance methods and other permitted contexts. Its lifetime is associated with its object.

**Static variable scope:**

A static field belongs to the class and can be accessed through permitted class contexts. It exists while its class remains loaded.

**Block scope:**

Variables declared inside a block `{ }` are accessible only within that block and nested blocks, subject to declaration rules.

**Important distinction:**
- Scope is about name accessibility.
- Lifetime is about existence.
- Access modifiers control accessibility across classes and packages; they are not the same as local block scope.
"""
            },
            {
                "heading": "6. Variable Shadowing",
                "body": """
Variable shadowing occurs when a variable declared in an inner scope has the same name as a variable in an outer scope.

Example:

```java
class Main {
    public static void main(String[] args) {
        int number = 10;

        if (true) {
            int another = 20;
            System.out.println(number);
            System.out.println(another);
        }
    }
}
```

Java does not allow a local variable to redeclare a local variable with the same name in an overlapping enclosing local scope.

However, a local variable can have the same name as an instance field. In that case, `this` can refer to the instance field inside an instance context.
"""
            },
            {
                "heading": "7. Constants in Java",
                "body": """
A constant is a value that should not be reassigned after initialization.

Java uses the `final` keyword to declare variables that can be assigned only once.

Example:

```java
final double PI = 3.14159;
```

Trying to reassign it causes a compilation error:

```java
// PI = 3.14;
```

**Naming convention:** Constant names are commonly written in uppercase with underscores.

```java
final int MAX_SIZE = 100;
```

A blank final variable is declared without an initial value and must be assigned exactly once according to Java's definite-assignment rules.
"""
            },
            {
                "heading": "8. Literals in Java",
                "body": """
A literal is a fixed value written directly in source code.

**Integer literals:**

```java
int a = 100;
int binary = 0b1010;
int octal = 012;
int hexadecimal = 0xA;
long large = 100000L;
```

**Floating-point literals:**

```java
double price = 99.99;
float rate = 5.5f;
```

**Character literal:**

```java
char grade = 'A';
```

**String literal:**

```java
String name = "Java";
```

**Boolean literals:**

```java
boolean active = true;
boolean completed = false;
```

**Null literal:**

```java
String value = null;
```

The null literal represents the absence of a reference value.

Note: `null` cannot be assigned to a primitive variable.
"""
            },
            {
                "heading": "9. var — Local Variable Type Inference",
                "body": """
From Java 10, `var` can be used for local variable type inference.

Example:

```java
var number = 100;
var name = "Java";
```

The compiler infers the types as `int` and `String`.

Important rules:
- `var` is not a new data type.
- The variable still has a fixed compile-time type.
- An initializer is required.
- It cannot be used for fields.
- It cannot be used as a method parameter type in ordinary declarations.
- It cannot be initialized with only `null` because the compiler cannot infer a type.

Example:

```java
// var value;       // Invalid
// var data = null; // Invalid
```
"""
            },
            {
                "heading": "10. Default Values of Variables",
                "body": """
Instance fields and static fields receive default values if they are not explicitly initialized.

| Type | Default value |
|---|---|
| byte, short, int | 0 |
| long | 0L |
| float | 0.0f |
| double | 0.0d |
| char | '\\u0000' |
| boolean | false |
| Reference types | null |

Local variables do not receive an automatically usable default value. They must be definitely assigned before use.

Example:

```java
class Student {
    int age;
    boolean passed;
    String name;

    void display() {
        System.out.println(age);
        System.out.println(passed);
        System.out.println(name);
    }
}
```

Output:

```text
0
false
null
```
"""
            }
        ],
        "code": """class Student {
    String name;
    int age;

    static String college = "BBAU";

    void display() {
        int marks = 90;
        final int MAX_MARKS = 100;

        System.out.println("Name: " + name);
        System.out.println("Age: " + age);
        System.out.println("College: " + college);
        System.out.println("Marks: " + marks);
        System.out.println("Maximum: " + MAX_MARKS);
    }

    public static void main(String[] args) {
        Student student = new Student();

        student.name = "Aman";
        student.age = 20;

        student.display();
    }
}""",
        "output": """Name: Aman
Age: 20
College: BBAU
Marks: 90
Maximum: 100""",
        "diagram": """digraph Variables {
    rankdir=TB;
    node [shape=box, style="rounded,filled", fillcolor="#E8F0FE"];
    A [label="Java Variables"];
    B [label="Local Variables"];
    C [label="Instance Variables"];
    D [label="Static Variables"];
    E [label="Block / Method Scope"];
    F [label="Object-specific"];
    G [label="Class-level shared field"];
    A -> B;
    A -> C;
    A -> D;
    B -> E;
    C -> F;
    D -> G;
}""",
        "related": [
            ("Data Types", "data_types"),
            ("Type Conversion", "type_conversion"),
            ("First Java Program", "first_program")
        ],
        "exam_points": [
            "Local variables must be initialized before use.",
            "Instance variables belong to objects.",
            "Static variables belong to classes.",
            "Local variable scope is determined by its enclosing block or method.",
            "Scope and lifetime are different concepts.",
            "final variables cannot be reassigned after assignment.",
            "Literals are fixed values written directly in source code.",
            "Java identifiers are case-sensitive.",
            "var supports local variable type inference from Java 10.",
            "Fields receive default values; local variables do not receive automatically usable default values."
        ]
    }
}
