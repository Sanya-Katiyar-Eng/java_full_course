
NOTES = {
    "strings_intro": {
        "title": "Introduction to Strings in Java",
        "unit": "Unit II — Object-Oriented Programming",
        "sections": [
            {
                "heading": "1. What is a String?",
                "body": """
A **String** is a sequence of characters used to represent text.

In Java, String is a predefined class available in the `java.lang` package.

Example:

```java
String name = "Sanya";
```

Important characteristics:

- String is a class, not a primitive data type.
- String objects are immutable.
- String literals can be stored in the String Constant Pool.
- Strings can be created using literals or the `new` keyword.
- String provides many built-in methods for text manipulation.
"""
            },
            {
                "heading": "2. Declaration of String",
                "body": """
A String variable can be declared as:

```java
String name;
```

A value can be assigned later:

```java
name = "Java";
```

Declaration and initialization together:

```java
String language = "Java";
```

String belongs to `java.lang`, so it does not need an explicit import.
"""
            },
            {
                "heading": "3. Creating Strings Using Literals",
                "body": """
A String literal is written inside double quotation marks.

```java
String s1 = "Java";
String s2 = "Programming";
```

Example:

```java
String city = "Prayagraj";
System.out.println(city);
```

String literals are interned. Identical string literals can refer to the same String object in the String Constant Pool.
"""
            },
            {
                "heading": "4. Creating Strings Using the new Keyword",
                "body": """
A String object can also be created using `new`.

```java
String s1 = new String("Java");
```

This explicitly creates a new String object.

Compare:

```java
String a = "Java";
String b = "Java";
String c = new String("Java");
```

Here a and b can refer to the same interned object, while c refers to a separately created String object.
"""
            },
            {
                "heading": "5. String Constant Pool",
                "body": """
The **String Constant Pool** is a special mechanism used by the JVM to reuse interned String objects.

Example:

```java
String a = "Java";
String b = "Java";

System.out.println(a == b);
```

Output:

```text
true
```

Both references can point to the same pooled object.

Now:

```java
String c = new String("Java");
System.out.println(a == c);
```

Output:

```text
false
```

The `new` expression creates a distinct object.

Conceptual diagram:

```text
a --------+
          |
          v
      String Pool
      +--------+
      | "Java" |
      +--------+
          ^
          |
b --------+

c --------> Separate String Object
```
"""
            },
            {
                "heading": "6. The intern() Method",
                "body": """
The `intern()` method returns the canonical pooled representation of a String.

Example:

```java
String a = new String("Java");
String b = a.intern();
String c = "Java";

System.out.println(b == c);
```

Output:

```text
true
```

The method is useful when canonical String references are required. For ordinary content comparison, prefer `equals()`.
"""
            },
            {
                "heading": "7. String Length",
                "body": """
The `length()` method returns the number of UTF-16 code units in a String.

```java
String s = "Java";

System.out.println(s.length());
```

Output:

```text
4
```

Important distinction:

- Array length: `arr.length`
- String length: `str.length()`

For Unicode text, `length()` does not always equal the number of user-perceived characters.
"""
            },
            {
                "heading": "8. String Indexing",
                "body": """
String indexing starts from zero.

```java
String s = "JAVA";
```

```text
Index:  0  1  2  3
Value:  J  A  V  A
```

A character can be accessed using:

```java
System.out.println(s.charAt(2));
```

Output:

```text
V
```

Accessing an invalid index causes `StringIndexOutOfBoundsException`.
"""
            },
            {
                "heading": "9. Strings and Characters",
                "body": """
A String can contain multiple characters, while a `char` represents one UTF-16 code unit.

```java
char ch = 'A';
String s = "Apple";
```

Difference:

| char | String |
|---|---|
| Primitive type | Class |
| Single UTF-16 code unit | Sequence of UTF-16 code units |
| Uses single quotes | Uses double quotes |
| Cannot be null | Can be null reference |

Some Unicode characters require two char values (a surrogate pair).
"""
            },
            {
                "heading": "10. String Concatenation",
                "body": """
Concatenation joins Strings.

Using the `+` operator:

```java
String first = "Hello";
String second = "Java";

String result = first + " " + second;

System.out.println(result);
```

Output:

```text
Hello Java
```

Using concat():

```java
String result = "Hello".concat(" World");
```

Concatenation creates a result String. Existing String objects are not modified.
"""
            },
            {
                "heading": "11. String Concatenation with Other Data Types",
                "body": """
The `+` operator can combine Strings with other values.

```java
int age = 20;

String message = "Age: " + age;

System.out.println(message);
```

Output:

```text
Age: 20
```

Evaluation order matters:

```java
System.out.println(10 + 20 + "Java");
System.out.println("Java" + 10 + 20);
```

Output:

```text
30Java
Java1020
```

When a String is encountered in a left-to-right `+` expression, subsequent operands are concatenated as text.
"""
            },
            {
                "heading": "12. Escape Sequences in Strings",
                "body": """
Escape sequences represent special characters.

| Escape sequence | Meaning |
|---|---|
| `\\n` | New line |
| `\\t` | Horizontal tab |
| `\\b` | Backspace |
| `\\r` | Carriage return |
| `\\f` | Form feed |
| `\\'` | Single quote |
| `\\"` | Double quote |
| `\\\\` | Backslash |

Example:

```java
System.out.println("Hello\\nJava");
System.out.println("Name:\\tSanya");
```

Output:

```text
Hello
Java
Name:   Sanya
```
"""
            },
            {
                "heading": "13. Text Blocks",
                "body": '''
Java supports text blocks for multiline String content.

```java
String message = """
    Welcome to Java
    Learn Programming
    Practice Daily
    """;

System.out.println(message);
```

Text blocks were finalized in Java 15.

They are useful for multiline text, JSON-like text and formatted messages.
'''
            },
            {
                "heading": "14. String and Memory",
                "body": """
String variables hold references to String objects.

Example:

```java
String s1 = "Hello";
String s2 = s1;
```

Both references initially point to the same String object.

Because String is immutable, operations that appear to modify text create or return a different String rather than changing the existing object.
"""
            },
            {
                "heading": "15. String vs StringBuilder vs StringBuffer",
                "body": """
| Feature | String | StringBuilder | StringBuffer |
|---|---|---|---|
| Mutable | No | Yes | Yes |
| Thread-safe methods | Immutable object behavior | No synchronization | Synchronized methods |
| Modification | Creates a new result | Modifies same builder | Modifies same buffer |
| Common use | Fixed text | Repeated changes in one thread | Shared mutable text with synchronization |

StringBuilder is generally preferred for repeated String modifications in a single thread.
"""
            },
            {
                "heading": "16. Important String Methods Preview",
                "body": """
Some important methods:

| Method | Purpose |
|---|---|
| `length()` | Returns length |
| `charAt()` | Returns character at index |
| `substring()` | Extracts part of String |
| `equals()` | Compares contents |
| `equalsIgnoreCase()` | Case-insensitive comparison |
| `toUpperCase()` | Converts to uppercase |
| `toLowerCase()` | Converts to lowercase |
| `trim()` | Removes leading and trailing basic whitespace characters |
| `strip()` | Removes leading and trailing Unicode whitespace |
| `contains()` | Checks whether text is present |
| `replace()` | Replaces matching text |
| `split()` | Splits String using a regular expression |

These methods are explained in detail in the next topic.
"""
            },
            {
                "heading": "17. Common String Errors",
                "body": """
**1. Using single quotes for a String**

```java
// String s = 'Java'; // Incorrect
String s = "Java";
```

**2. Comparing content using ==**

```java
// Prefer equals() for content comparison.
s1.equals(s2);
```

**3. Calling methods on null**

```java
String s = null;
// s.length(); // NullPointerException
```

**4. Using an invalid index**

```java
String s = "Java";
// s.charAt(4); // StringIndexOutOfBoundsException
```
"""
            }
        ],
        "code": """public class Main {
    public static void main(String[] args) {
        String s1 = "Java";
        String s2 = "Java";
        String s3 = new String("Java");

        System.out.println("String: " + s1);
        System.out.println("Length: " + s1.length());
        System.out.println("Character: " + s1.charAt(2));

        System.out.println("s1 == s2: " + (s1 == s2));
        System.out.println("s1 == s3: " + (s1 == s3));
        System.out.println("s1 equals s3: " + s1.equals(s3));

        String result = "Hello".concat(" Java");
        System.out.println(result);

        System.out.println("Uppercase: " + s1.toUpperCase());
    }
}""",
        "output": """String: Java
Length: 4
Character: v
s1 == s2: true
s1 == s3: false
s1 equals s3: true
Hello Java
Uppercase: JAVA""",
        "diagram": """digraph StringPool {
    graph [rankdir=TB, bgcolor="transparent"];
    node [shape=box, style="rounded,filled", fillcolor="#263449", fontcolor="white", color="#7C9CCB"];
    edge [color="#9CA3AF"];

    A [label="String a = \\"Java\\""];
    B [label="String b = \\"Java\\""];
    C [label="String c = new String(\\"Java\\")"];
    P [label="String Constant Pool: Java"];
    H [label="Separate String Object: Java"];

    A -> P;
    B -> P;
    C -> H;
}""",
        "related": [
            ("String Methods", "string_methods"),
            ("String Comparison", "string_comparison"),
            ("String Immutability", "string_immutability"),
            ("StringBuffer", "stringbuffer"),
            ("StringBuilder", "stringbuilder")
        ],
        "exam_points": [
            "String is a class in java.lang.",
            "String is immutable.",
            "String literals are interned.",
            "The new keyword creates a separate String object.",
            "The intern() method returns the canonical pooled representation.",
            "String length is accessed using length().",
            "String indexing starts at zero.",
            "The + operator performs concatenation when a String operand is involved.",
            "Use equals() for content comparison.",
            "String uses UTF-16 code units.",
            "Text blocks were finalized in Java 15.",
            "Calling methods on a null String reference causes NullPointerException."
        ]
    }
}
