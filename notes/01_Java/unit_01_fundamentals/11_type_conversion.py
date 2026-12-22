
NOTES = {
    "type_conversion": {
        "title": "Type Conversion and Type Casting",
        "unit": "Unit I — Java Fundamentals",

        "sections": [
            {
                "heading": "1. Introduction to Type Conversion",
                "body": """
**Type Conversion** means changing a value from one data type into another data type.

Java provides two main ways to convert data types:

1. **Widening Conversion (Implicit Conversion)**
2. **Narrowing Conversion (Explicit Conversion or Type Casting)**

Example:

```java
int number = 100;
double result = number;
```

Here, an `int` value is automatically converted into `double`.

The value becomes `100.0`.
"""
            },

            {
                "heading": "2. Widening Type Conversion",
                "body": """
Widening means converting a smaller-range data type into a larger-range compatible data type.

It is generally performed automatically by Java.

**Conversion order:**

`byte → short → int → long → float → double`

`char → int → long → float → double`

Important:
- `byte` can convert to `short`, `int`, `long`, `float` and `double`.
- `short` can convert to `int`, `long`, `float` and `double`.
- `char` can convert to `int`, `long`, `float` and `double`.
- `boolean` cannot be converted into any numeric type.
- `char` and `short` are not directly interchangeable through widening.

**Example:**

```java
public class Main {
    public static void main(String[] args) {
        int number = 25;
        double result = number;

        System.out.println(number);
        System.out.println(result);
    }
}
```

**Output:**

```text
25
25.0
```

The conversion happens automatically because `double` can represent the value.
"""
            },

            {
                "heading": "3. Narrowing Type Conversion",
                "body": """
Narrowing means converting a larger-range data type into a smaller-range data type.

Java generally requires explicit casting because information may be lost.

**Syntax:**

```java
targetDataType variable = (targetDataType) value;
```

**Example:**

```java
public class Main {
    public static void main(String[] args) {
        double price = 99.99;

        int result = (int) price;

        System.out.println(price);
        System.out.println(result);
    }
}
```

**Output:**

```text
99.99
99
```

The decimal part is removed. It is not rounded.

**Important points:**
- Explicit casting may cause data loss.
- Converting a floating-point number to an integer removes its fractional part.
- Casting does not guarantee that the original value can be represented correctly.
"""
            },

            {
                "heading": "4. Widening vs Narrowing",
                "body": """
| Widening | Narrowing |
|---|---|
| Smaller range to larger range | Larger range to smaller range |
| Usually automatic | Usually requires explicit cast |
| Generally safer | May lose information |
| Example: int to double | Example: double to int |

Remember: Widening does not always mean perfect precision preservation. For example, converting a very large `long` value to `float` may lose precision.
"""
            },

            {
                "heading": "5. Type Casting with Different Data Types",
                "body": """
**A. double to int**

```java
double a = 45.89;
int b = (int) a;
System.out.println(b);
```

Output: `45`

**B. int to byte**

```java
int a = 130;
byte b = (byte) a;
System.out.println(b);
```

Output: `-126`

Why? A Java `byte` stores values from -128 to 127. The narrowing conversion keeps the low-order bits, producing -126 in this case.

**C. char to int**

```java
char ch = 'A';
int value = ch;
System.out.println(value);
```

Output: `65`

**D. int to char**

```java
int value = 66;
char ch = (char) value;
System.out.println(ch);
```

Output: `B`

Characters use numeric Unicode values. Java's `char` represents a UTF-16 code unit.
"""
            },

            {
                "heading": "6. Type Promotion in Expressions",
                "body": """
Java performs automatic numeric promotion while evaluating arithmetic expressions.

**Rule 1:** `byte`, `short` and `char` are promoted to `int` when used in most arithmetic expressions.

Example:

```java
byte a = 10;
byte b = 20;

// byte result = a + b;  // Compilation error
int result = a + b;

System.out.println(result);
```

Output:

```text
30
```

**Rule 2:** If an expression contains `double`, the numeric calculation is generally performed as `double`.

**Rule 3:** Otherwise, if it contains `float`, the calculation is generally performed as `float`.

**Rule 4:** Otherwise, if it contains `long`, the calculation is generally performed as `long`.

**Rule 5:** Otherwise, the calculation is generally performed as `int`.

Example:

```java
int a = 10;
double b = 5.5;

double result = a + b;

System.out.println(result);
```

Output:

```text
15.5
```
"""
            },

            {
                "heading": "7. Compound Assignment and Casting",
                "body": """
Compound assignment operators include:

`+=`, `-=`, `*=`, `/=`, `%=`

An important Java rule is that compound assignment performs an implicit conversion back to the type of the left-hand variable.

Example:

```java
byte number = 10;

number += 5;

System.out.println(number);
```

Output:

```text
15
```

But this is different:

```java
byte number = 10;

// number = number + 5;  // Compilation error
number = (byte) (number + 5);
```

Why?

`number + 5` produces an `int` result because `byte` is promoted to `int` in arithmetic expressions.

The compound assignment `number += 5` automatically includes the conversion back to `byte`.
"""
            },

            {
                "heading": "8. Type Conversion vs Parsing",
                "body": """
Type conversion and parsing are different operations.

**Type conversion:** Changes a value from one compatible data type to another.

**Parsing:** Converts text representing a value into a numeric or other data type.

Example:

```java
public class Main {
    public static void main(String[] args) {
        String text = "123";

        int number = Integer.parseInt(text);

        System.out.println(number + 10);
    }
}
```

Output:

```text
133
```

Common parsing methods:

| Method | Purpose |
|---|---|
| `Integer.parseInt()` | String to int |
| `Double.parseDouble()` | String to double |
| `Float.parseFloat()` | String to float |
| `Long.parseLong()` | String to long |
| `Boolean.parseBoolean()` | String to boolean |

Note: `Integer.parseInt("12.5")` throws `NumberFormatException` because `12.5` is not a valid integer representation.
"""
            },

            {
                "heading": "9. Converting Numbers into Strings",
                "body": """
Java provides methods to convert numeric values into String objects.

**Using String.valueOf():**

```java
int number = 100;
String text = String.valueOf(number);

System.out.println(text);
```

**Using Integer.toString():**

```java
int number = 100;
String text = Integer.toString(number);

System.out.println(text);
```

**Using concatenation:**

```java
int number = 100;
String text = number + "";

System.out.println(text);
```

All three approaches produce the text `"100"`.

For explicit and readable conversion, prefer `String.valueOf()` or the appropriate wrapper class method.
"""
            },

            {
                "heading": "10. Important Rules and Common Mistakes",
                "body": """
1. `boolean` cannot be converted into numeric types.
2. `byte`, `short` and `char` are promoted to `int` in most arithmetic expressions.
3. Narrowing conversions require explicit casting in ordinary assignments.
4. Casting a `double` to `int` removes the fractional part; it does not round.
5. `char` can be converted to an integer numeric value.
6. `String` is not a primitive data type.
7. Parsing a String is not the same as numeric type casting.
8. Compound assignment operators include an implicit conversion back to the left-hand type.
9. Widening a `long` to `float` can lose precision.
10. Casting an out-of-range integer to `byte` can change its value.
"""
            }
        ],

        "code": """public class Main {
    public static void main(String[] args) {

        // Widening conversion
        int number = 50;
        double widened = number;

        // Narrowing conversion
        double price = 99.99;
        int narrowed = (int) price;

        // Type promotion
        byte a = 10;
        byte b = 20;
        int sum = a + b;

        // Character conversion
        char ch = 'A';
        int asciiValue = ch;

        // Parsing
        String text = "123";
        int parsedNumber = Integer.parseInt(text);

        System.out.println("Widening: " + widened);
        System.out.println("Narrowing: " + narrowed);
        System.out.println("Sum: " + sum);
        System.out.println("Character value: " + asciiValue);
        System.out.println("Parsed number: " + parsedNumber);
    }
}""",

        "output": """Widening: 50.0
Narrowing: 99
Sum: 30
Character value: 65
Parsed number: 123""",

        "diagram": """digraph TypeConversion {
    rankdir=TB;
    node [shape=box, style="rounded,filled", fillcolor="#E8F0FE", color="#315A9B"];

    A [label="Type Conversion"];
    B [label="Widening Conversion\\nImplicit / Automatic"];
    C [label="Narrowing Conversion\\nExplicit / Casting"];
    D [label="Smaller type to larger type"];
    E [label="Larger type to smaller type"];
    F [label="Usually safer"];
    G [label="May lose information"];

    A -> B;
    A -> C;
    B -> D;
    B -> F;
    C -> E;
    C -> G;
}""",

        "related": [
            ("Data Types", "data_types"),
            ("Variables, Constants and Literals", "variables"),
            ("Operators and Precedence", "operators"),
            ("First Java Program", "first_program")
        ],

        "exam_points": [
            "Widening conversion is generally automatic.",
            "Narrowing conversion generally requires explicit casting.",
            "byte, short and char are promoted to int in most arithmetic expressions.",
            "Casting double to int removes the fractional part.",
            "char 'A' has the numeric value 65.",
            "A byte stores values from -128 to 127.",
            "boolean cannot be converted into numeric data types.",
            "Compound assignment includes implicit conversion to the left-hand type.",
            "Integer.parseInt() converts a valid integer String into int.",
            "String.valueOf() converts a value into a String representation."
        ]
    }
}
