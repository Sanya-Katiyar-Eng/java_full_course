
NOTES = {
    "wrapper_classes": {
        "title": "Wrapper Classes in Java",
        "unit": "Unit II — Object-Oriented Programming",
        "sections": [
            {
                "heading": "1. Introduction to Wrapper Classes",
                "body": """
Wrapper classes convert primitive values into objects.

Java has eight primitive data types. Each has a corresponding wrapper class.

| Primitive | Wrapper Class |
|---|---|
| byte | Byte |
| short | Short |
| int | Integer |
| long | Long |
| float | Float |
| double | Double |
| char | Character |
| boolean | Boolean |

Wrapper classes belong to the `java.lang` package.

Example:

```java
int a = 10;

Integer obj = Integer.valueOf(a);

System.out.println(obj);
```

Output:

```text
10
```
"""
            },
            {
                "heading": "2. Why Wrapper Classes Are Needed",
                "body": """
Wrapper classes are useful because Java collections and generics work with reference types rather than primitive types.

Important uses:

1. Store primitive values in collections such as ArrayList.
2. Convert Strings into numeric values.
3. Use utility methods provided by wrapper classes.
4. Represent the absence of a value using null.
5. Work with APIs that require objects.

Example:

```java
ArrayList<Integer> numbers = new ArrayList<>();

numbers.add(10);
numbers.add(20);
```

ArrayList<Integer> cannot directly use primitive int as its generic type.
"""
            },
            {
                "heading": "3. Boxing",
                "body": """
Boxing means converting a primitive value into its corresponding wrapper object.

Explicit boxing:

```java
int a = 10;

Integer obj = Integer.valueOf(a);
```

Here, valueOf() creates or returns an Integer object representing the value.

Boxing is the conversion of a primitive into a wrapper object.
"""
            },
            {
                "heading": "4. Unboxing",
                "body": """
Unboxing means converting a wrapper object into its corresponding primitive value.

```java
Integer obj = Integer.valueOf(20);

int a = obj.intValue();

System.out.println(a);
```

Output:

```text
20
```

Common unboxing methods:

| Wrapper | Method |
|---|---|
| Integer | intValue() |
| Double | doubleValue() |
| Float | floatValue() |
| Long | longValue() |
| Short | shortValue() |
| Byte | byteValue() |
| Character | charValue() |
| Boolean | booleanValue() |
"""
            },
            {
                "heading": "5. Autoboxing",
                "body": """
Autoboxing is the automatic conversion of a primitive into its corresponding wrapper object by the compiler.

```java
int a = 100;

Integer obj = a;

System.out.println(obj);
```

Output:

```text
100
```

The compiler performs a conversion equivalent to:

```java
Integer obj = Integer.valueOf(a);
```
"""
            },
            {
                "heading": "6. Auto-unboxing",
                "body": """
Auto-unboxing is the automatic conversion of a wrapper object into a primitive.

```java
Integer obj = 50;

int a = obj;

System.out.println(a);
```

Output:

```text
50
```

Important warning:

```java
Integer obj = null;

// int a = obj; // NullPointerException
```

Unboxing a null wrapper reference causes NullPointerException.
"""
            },
            {
                "heading": "7. Converting String to Integer",
                "body": """
The parseInt() method converts a numeric String into primitive int.

```java
String s = "123";

int num = Integer.parseInt(s);

System.out.println(num + 10);
```

Output:

```text
133
```

The valueOf() method returns an Integer object.

```java
Integer num = Integer.valueOf("123");
```

Difference:

| parseInt() | valueOf() |
|---|---|
| Returns primitive int | Returns Integer object |
| Used for numeric conversion | Returns wrapper object |
"""
            },
            {
                "heading": "8. Converting String to Other Numeric Types",
                "body": """
Common parsing methods:

```java
int a = Integer.parseInt("10");
double b = Double.parseDouble("12.5");
float c = Float.parseFloat("5.5");
long d = Long.parseLong("1000");
short e = Short.parseShort("20");
byte f = Byte.parseByte("5");
```

Invalid numeric text causes NumberFormatException.

Example:

```java
int num = Integer.parseInt("Java");
```

This throws NumberFormatException.
"""
            },
            {
                "heading": "9. Converting Number to String",
                "body": """
Wrapper classes provide toString() methods.

```java
int num = 100;

String s1 = Integer.toString(num);
String s2 = String.valueOf(num);

System.out.println(s1 + 20);
System.out.println(s2 + 30);
```

Output:

```text
10020
10030
```

Both results are Strings, so + performs concatenation.
"""
            },
            {
                "heading": "10. Useful Integer Methods",
                "body": """
Important Integer methods:

| Method | Purpose |
|---|---|
| parseInt() | Converts String to int |
| valueOf() | Returns Integer object |
| intValue() | Converts Integer to int |
| compare() | Compares two int values |
| max() | Returns larger value |
| min() | Returns smaller value |
| sum() | Adds two int values |
| toBinaryString() | Converts to binary String |
| toHexString() | Converts to hexadecimal String |
| toOctalString() | Converts to octal String |

Example:

```java
System.out.println(Integer.max(10, 20));
System.out.println(Integer.toBinaryString(10));
System.out.println(Integer.sum(5, 10));
```

Output:

```text
20
1010
15
```
"""
            },
            {
                "heading": "11. Character Wrapper Methods",
                "body": """
Character provides utility methods for checking and converting characters.

```java
char ch = 'A';

System.out.println(Character.isLetter(ch));
System.out.println(Character.isDigit(ch));
System.out.println(Character.isUpperCase(ch));
System.out.println(Character.toLowerCase(ch));
```

Output:

```text
true
false
true
a
```

Important methods:

- isLetter()
- isDigit()
- isWhitespace()
- isUpperCase()
- isLowerCase()
- toUpperCase()
- toLowerCase()
"""
            },
            {
                "heading": "12. Wrapper Classes and Immutability",
                "body": """
Wrapper classes are immutable.

Once a wrapper object is created, its represented value cannot be changed.

Example:

```java
Integer a = 10;

a = a + 5;

System.out.println(a);
```

Output:

```text
15
```

The original Integer object is not modified. The expression produces a value that is assigned through a new or reused wrapper reference as appropriate.
"""
            },
            {
                "heading": "13. Wrapper Classes and Collections",
                "body": """
Collections store objects, so wrapper classes allow primitive values to be used with them.

```java
import java.util.ArrayList;

public class Main {
    public static void main(String[] args) {
        ArrayList<Integer> list = new ArrayList<>();

        list.add(10);
        list.add(20);
        list.add(30);

        int sum = 0;

        for (Integer value : list) {
            sum += value;
        }

        System.out.println(sum);
    }
}
```

Output:

```text
60
```

Autoboxing and unboxing happen automatically in this example.
"""
            },
            {
                "heading": "14. Wrapper Class Caching",
                "body": """
Some wrapper classes cache commonly used values.

For Integer, values from -128 to 127 are guaranteed to be cached by valueOf() and autoboxing.

Example:

```java
Integer a = 100;
Integer b = 100;

System.out.println(a == b);
```

Output:

```text
true
```

For values outside the guaranteed cache range, do not depend on reference equality.

```java
Integer x = 1000;
Integer y = 1000;

System.out.println(x.equals(y));
```

Output:

```text
true
```

Use equals() to compare wrapper values.
"""
            },
            {
                "heading": "15. Primitive vs Wrapper Class",
                "body": """
| Primitive | Wrapper |
|---|---|
| int | Integer |
| char | Character |
| double | Double |
| float | Float |
| boolean | Boolean |
| Stores primitive value | Reference to object |
| Cannot be null | Can be null |
| Generally less memory overhead | Object memory overhead |
| Cannot be used as generic type | Can be used as generic type |
"""
            },
            {
                "heading": "16. Important Exam Points",
                "body": """
- Java provides eight wrapper classes.
- Integer is the wrapper for int.
- Character is the wrapper for char.
- Boxing converts primitive to wrapper object.
- Unboxing converts wrapper to primitive.
- Autoboxing and auto-unboxing are automatic.
- parseInt() returns primitive int.
- valueOf() returns an Integer object.
- Wrapper classes are immutable.
- Unboxing null causes NullPointerException.
- Invalid numeric String parsing causes NumberFormatException.
- Use equals() to compare wrapper values.
"""
            }
        ],
        "code": """public class Main {
    public static void main(String[] args) {
        int a = 100;

        Integer obj = a;

        System.out.println("Autoboxing: " + obj);

        int b = obj;

        System.out.println("Unboxing: " + b);

        String s = "250";

        int num = Integer.parseInt(s);

        System.out.println("Parsed value: " + num);

        System.out.println("Binary: " +
            Integer.toBinaryString(num));

        System.out.println("Maximum: " +
            Integer.max(100, 200));

        char ch = 'A';

        System.out.println("Letter: " +
            Character.isLetter(ch));

        System.out.println("Lowercase: " +
            Character.toLowerCase(ch));
    }
}""",
        "output": """Autoboxing: 100
Unboxing: 100
Parsed value: 250
Binary: 11111010
Maximum: 200
Letter: true
Lowercase: a""",
        "diagram": """digraph Wrapper {
    graph [rankdir=LR, bgcolor="transparent"];
    node [shape=box, style="rounded,filled", fillcolor="#263449", fontcolor="white", color="#7C9CCB"];
    edge [color="#9CA3AF"];
    A [label="Primitive int"];
    B [label="Integer Object"];
    A -> B [label="Boxing"];
    B -> A [label="Unboxing"];
}""",
        "related": [
            ("String Introduction", "strings_intro"),
            ("String Methods", "string_methods"),
            ("StringBuilder", "stringbuilder")
        ],
        "exam_points": [
            "Integer is the wrapper class for int.",
            "Character is the wrapper class for char.",
            "Boxing converts primitive to object.",
            "Unboxing converts object to primitive.",
            "Autoboxing is automatic boxing.",
            "parseInt() returns int.",
            "valueOf() returns Integer.",
            "Wrapper classes are immutable.",
            "Unboxing null causes NullPointerException.",
            "Invalid numeric text causes NumberFormatException.",
            "Use equals() for value comparison."
        ]
    }
}
