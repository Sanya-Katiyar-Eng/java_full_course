
NOTES = {

    "data_types": {

        "title": "Data Types in Java",

        "unit": "Unit I — Java Fundamentals",

        "sections": [

            {
                "heading": "1. What is a Data Type?",

                "body": """
A **Data Type** specifies the type of value that a variable
can store.

It tells the Java compiler:

1. What kind of data is being stored.
2. How much memory is required according to the type.
3. What range of values can be represented.
4. Which operations are valid for that type.

For example:

```java
int age = 20;
double price = 99.50;
char grade = 'A';
boolean passed = true;
```

Here:

- `int` stores an integer value.
- `double` stores a floating-point value.
- `char` stores a single UTF-16 code unit.
- `boolean` stores either `true` or `false`.

The type written before a variable name is its declared
data type.

Related topic: [Variables](?note=variables).
"""
            },

            {
                "heading": "2. Classification of Java Data Types",

                "body": """
Java data types are broadly classified into two categories:

**A. Primitive Data Types**

These are the eight built-in data types provided by Java.

1. byte
2. short
3. int
4. long
5. float
6. double
7. char
8. boolean

**B. Non-Primitive (Reference) Types**

These represent references to objects or arrays.

Examples include:

- String
- Arrays
- Classes
- Interfaces
- Enums

Important distinction:

Primitive variables store values directly according to
their primitive type.

Reference variables hold references to objects or arrays.
"""
            },

            {
                "heading": "3. Primitive Data Types",

                "body": """
Java has exactly eight primitive data types.

**1. byte**

- Size: 8 bits
- Signed integer type
- Range: -128 to 127
- Default value for an instance field: 0

Example:

```java
byte age = 20;
```

**2. short**

- Size: 16 bits
- Signed integer type
- Range: -32,768 to 32,767

Example:

```java
short marks = 25000;
```

**3. int**

- Size: 32 bits
- Signed integer type
- Range: -2,147,483,648 to 2,147,483,647

Example:

```java
int population = 100000;
```

**4. long**

- Size: 64 bits
- Signed integer type
- Used for larger integer values.

Example:

```java
long distance = 9876543210L;
```

The suffix `L` indicates a long literal.

**5. float**

- Size: 32 bits
- IEEE 754 single-precision floating-point type.
- Provides approximately 6–7 decimal digits of precision.

Example:

```java
float percentage = 85.5f;
```

The suffix `f` or `F` indicates a float literal.

**6. double**

- Size: 64 bits
- IEEE 754 double-precision floating-point type.
- Provides approximately 15–16 decimal digits of precision.

Example:

```java
double salary = 45000.75;
```

A decimal literal without a suffix is normally a double.

**7. char**

- Size: 16 bits
- Represents a single UTF-16 code unit.
- Range: '\\u0000' to '\\uffff'.

Example:

```java
char grade = 'A';
```

A char literal uses single quotation marks.

**8. boolean**

- Stores one of two logical values: `true` or `false`.
- Used in conditions and logical expressions.

Example:

```java
boolean isPassed = true;
```

Java does not define a fixed storage size for boolean
variables as part of the language specification.
"""
            },

            {
                "heading": "4. Primitive Data Type Summary Table",

                "body": """
| Data Type | Size | Description |
|---|---:|---|
| byte | 8 bits | Small integer |
| short | 16 bits | Short integer |
| int | 32 bits | Standard integer |
| long | 64 bits | Large integer |
| float | 32 bits | Single precision |
| double | 64 bits | Double precision |
| char | 16 bits | UTF-16 code unit |
| boolean | Not fixed by specification | true or false |

**Important exam facts:**

- `int` is a 32-bit signed integer.
- `long` is a 64-bit signed integer.
- `float` is 32-bit floating point.
- `double` is 64-bit floating point.
- `char` is 16-bit.
- Java has eight primitive data types.
"""
            },

            {
                "heading": "5. Non-Primitive Data Types",

                "body": """
Non-primitive types are also known as reference types.

They are used to work with objects, arrays and other
user-defined or library-defined types.

**1. String**

String represents a sequence of characters.

```java
String name = "Sanya";
```

String is a class, not a primitive data type.

**2. Array**

An array stores multiple values of the same component
type in a single object.

```java
int[] numbers = {10, 20, 30};
```

**3. Class**

A class defines the structure and behaviour of objects.

```java
class Student {
    int rollNumber;
}
```

**4. Interface**

An interface defines a contract that implementing
classes can follow.

**5. Enum**

An enum defines a fixed set of named constants.

Example:

```java
enum Day {
    MONDAY, TUESDAY, WEDNESDAY
}
```

Remember: String, arrays, classes, interfaces and enums
are reference types, not primitive types.
"""
            },

            {
                "heading": "6. Default Values of Data Types",

                "body": """
Java provides default values for fields and array
components.

| Data Type | Default Value |
|---|---|
| byte | 0 |
| short | 0 |
| int | 0 |
| long | 0L |
| float | 0.0f |
| double | 0.0d |
| char | '\\u0000' |
| boolean | false |
| Reference type | null |

**Important:** Local variables do not automatically receive
default values. They must be initialized before use.

Example:

```java
public class Main {

    int number; // Instance field: default is 0

    public static void main(String[] args) {

        int value;

        // System.out.println(value);
        // Compilation error: variable might not
        // have been initialized.
    }
}
```
"""
            },

            {
                "heading": "7. Practical Java Program",

                "body": """
The following program demonstrates all eight primitive
data types.

Observe how each variable stores a different kind of value.
"""
            },

            {
                "heading": "8. Important Rules and Common Mistakes",

                "body": """
1. Java is case-sensitive.
2. `String` is a reference type, not a primitive type.
3. `int` is the default type for integer literals.
4. `double` is the default type for decimal floating-point literals.
5. Use `L` for long literals when needed.
6. Use `f` or `F` for float literals.
7. Character literals use single quotation marks.
8. String literals use double quotation marks.
9. A boolean value is either true or false.
10. Local variables must be initialized before use.

Examples:

```java
int number = 100;
long largeNumber = 100000L;
float percentage = 90.5f;
double amount = 100.75;
char letter = 'A';
String name = "Java";
boolean result = true;
```

Do not confuse `char` with `String`.
"""
            }
        ],

        "code": """public class Main {

    public static void main(String[] args) {

        byte a = 100;
        short b = 20000;
        int c = 500000;
        long d = 9876543210L;

        float e = 85.5f;
        double f = 99.99;

        char g = 'A';
        boolean h = true;

        System.out.println("byte: " + a);
        System.out.println("short: " + b);
        System.out.println("int: " + c);
        System.out.println("long: " + d);

        System.out.println("float: " + e);
        System.out.println("double: " + f);

        System.out.println("char: " + g);
        System.out.println("boolean: " + h);
    }
}""",

        "output": """byte: 100
short: 20000
int: 500000
long: 9876543210
float: 85.5
double: 99.99
char: A
boolean: true""",

        "diagram": """
digraph DataTypes {

    rankdir=TB;

    node [
        shape=box,
        style="rounded,filled",
        fontname="Arial"
    ];

    A [
        label="Java Data Types",
        fillcolor="#DCE6FF"
    ];

    B [
        label="Primitive Types",
        fillcolor="#E8F5E9"
    ];

    C [
        label="Reference Types",
        fillcolor="#FFF3E0"
    ];

    D [label="byte | short | int | long"];
    E [label="float | double"];
    F [label="char | boolean"];

    G [label="String"];
    H [label="Arrays"];
    I [label="Classes | Interfaces | Enums"];

    A -> B;
    A -> C;

    B -> D;
    B -> E;
    B -> F;

    C -> G;
    C -> H;
    C -> I;
}
""",

        "related": [
            ("Introduction to Java", "java_intro"),
            ("Variables and Constants", "variables"),
            ("Type Conversion and Casting", "type_conversion"),
            ("Operators", "operators"),
            ("First Java Program", "first_program")
        ],

        "exam_points": [
            "Java contains eight primitive data types.",
            "int occupies 32 bits.",
            "long occupies 64 bits.",
            "float occupies 32 bits.",
            "double occupies 64 bits.",
            "char occupies 16 bits.",
            "String is a reference type.",
            "The default value of boolean fields is false.",
            "Local variables must be initialized before use.",
            "Integer literals are normally int and decimal floating-point literals are normally double."
        ]
    }
}
