
NOTES = {
    "string_immutability": {
        "title": "String Immutability in Java",
        "unit": "Unit II — Object-Oriented Programming",
        "sections": [
            {
                "heading": "1. What is Immutability?",
                "body": """
An object is **immutable** when its observable state cannot be changed after it has been created.

Java String is immutable.

Once a String object is created, its character content cannot be modified.

Example:

```java
String s = "Java";
s.concat(" Programming");

System.out.println(s);
```

Output:

```text
Java
```

concat() returns another String. It does not modify the original object.
"""
            },
            {
                "heading": "2. Understanding String Immutability",
                "body": """
Consider:

```java
String s = "Java";

s = s.concat(" Programming");

System.out.println(s);
```

Output:

```text
Java Programming
```

Here the original String object is not changed.

The expression creates a result String and the variable s is reassigned to refer to that result.

Conceptual representation:

```text
Before:
s ----> "Java"

After concatenation and reassignment:
s ----> "Java Programming"
```
"""
            },
            {
                "heading": "3. Why is String Immutable?",
                "body": """
String immutability provides several advantages:

1. Security: text values cannot be modified through another reference.
2. String Pool reuse: interned Strings can be shared safely.
3. Thread safety: immutable String objects can be shared without synchronization for their content.
4. Stable hash code: the content used for hashing does not change.
5. Predictable behavior: String values remain unchanged after creation.

These properties make String useful for file paths, identifiers, keys and configuration values.
"""
            },
            {
                "heading": "4. String Reference Reassignment",
                "body": """
A String variable can be reassigned even though the String object is immutable.

```java
String s = "Hello";

s = "World";

System.out.println(s);
```

Output:

```text
World
```

The variable now refers to a different String value. Reassignment is not the same as modifying the original object.
"""
            },
            {
                "heading": "5. String Concatenation and New Objects",
                "body": """
Concatenation produces a result String.

```java
String a = "Hello";
String b = a + " World";

System.out.println(a);
System.out.println(b);
```

Output:

```text
Hello
Hello World
```

The original a remains unchanged.

The compiler may optimize concatenation expressions, so do not assume every concatenation always creates exactly one new runtime object in every situation.
"""
            },
            {
                "heading": "6. String Pool and Immutability",
                "body": """
String immutability makes String Pool sharing safe.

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

Both references may point to the same pooled String object.

If Strings were mutable, changing the content through one reference could unexpectedly affect other references. Immutability prevents this.
"""
            },
            {
                "heading": "7. String as a HashMap Key",
                "body": """
Strings are commonly used as keys in HashMap because their contents are immutable.

```java
import java.util.HashMap;

HashMap<String, Integer> map = new HashMap<>();

map.put("Java", 100);
map.put("Python", 90);

System.out.println(map.get("Java"));
```

Output:

```text
100
```

A key's hash code and equality behavior should remain stable while it is stored in a hash-based collection. String provides this stability through immutability.
"""
            },
            {
                "heading": "8. String Methods Do Not Modify the Original",
                "body": """
Methods such as toUpperCase(), replace() and substring() return String results.

```java
String s = "java";

s.toUpperCase();

System.out.println(s);
```

Output:

```text
java
```

To keep the returned result:

```java
s = s.toUpperCase();
```

Output after reassignment:

```text
JAVA
```
"""
            },
            {
                "heading": "9. String Immutability and Thread Safety",
                "body": """
Immutable objects are naturally safe to share across threads with respect to their immutable state.

Example:

```java
String message = "Hello Java";
```

Multiple threads can read the same String without needing synchronization to protect changes to its character content.

However, variables holding String references can still be reassigned, and shared mutable objects elsewhere still need appropriate thread-safety controls.
"""
            },
            {
                "heading": "10. String vs StringBuilder",
                "body": """
String is immutable, whereas StringBuilder is mutable.

Example:

```java
String s = "Java";
s = s + " Programming";
```

A result String is produced.

Using StringBuilder:

```java
StringBuilder sb = new StringBuilder("Java");
sb.append(" Programming");
```

The StringBuilder object is modified.

For repeated modifications, StringBuilder is generally more efficient than repeatedly creating intermediate String results.
"""
            },
            {
                "heading": "11. String vs StringBuffer",
                "body": """
StringBuffer is mutable and provides synchronized methods.

String:

- Immutable.
- Suitable for fixed text values.
- Content cannot be changed after creation.

StringBuffer:

- Mutable.
- Synchronized methods.
- Useful when a mutable text buffer is shared and method-level synchronization is appropriate.

Synchronization does not automatically make a sequence of multiple operations atomic.
"""
            },
            {
                "heading": "12. Can String Be Modified Using Reflection?",
                "body": """
Java String is designed to be immutable.

Reflection or low-level mechanisms should not be used to alter String internals. Such attempts can violate Java's assumptions, fail because of access restrictions, or produce unpredictable and unsafe behavior.

For legitimate text modification, use StringBuilder or StringBuffer.
"""
            },
            {
                "heading": "13. String Immutability and Security",
                "body": """
Immutability is useful when a String represents a value that should remain stable after creation.

Examples include:

- File names.
- Network addresses.
- Configuration identifiers.
- Class names.
- Database keys.

However, sensitive data such as passwords should not automatically be stored as Strings when mutable alternatives like char[] are required for controlled clearing. Even char[] clearing does not guarantee complete erasure of all copies in memory.
"""
            },
            {
                "heading": "14. Important Exam Difference",
                "body": """
| Feature | String | StringBuilder |
|---|---|---|
| Mutability | Immutable | Mutable |
| Modification | Returns result String | Modifies same builder |
| Repeated append | Can create many intermediate results | Usually efficient |
| Thread safety | Immutable content | Not synchronized |
| Common methods | concat(), substring() | append(), insert(), delete() |

StringBuffer is also mutable and has synchronized methods.
"""
            },
            {
                "heading": "15. Common Exam Questions",
                "body": """
**Question 1:**

```java
String s = "Java";
s.concat(" Programming");
System.out.println(s);
```

Answer: Java.

Reason: The returned String was not assigned.

**Question 2:**

```java
String s = "Java";
s = s.concat(" Programming");
System.out.println(s);
```

Answer: Java Programming.

Reason: The variable was reassigned to the result.

**Question 3:**

Why can two String literals safely refer to the same pooled object?

Answer: Because String is immutable.

**Question 4:**

Which class should be used for repeated text modifications in a single thread?

Answer: StringBuilder.
"""
            }
        ],
        "code": """public class Main {
    public static void main(String[] args) {
        String original = "Java";

        String result = original.concat(" Programming");

        System.out.println("Original: " + original);
        System.out.println("Result: " + result);

        StringBuilder builder = new StringBuilder("Java");
        builder.append(" Programming");

        System.out.println("Builder: " + builder);

        String a = "Java";
        String b = "Java";

        System.out.println("Same pooled reference: " + (a == b));
    }
}""",
        "output": """Original: Java
Result: Java Programming
Builder: Java Programming
Same pooled reference: true""",
        "diagram": """digraph StringImmutability {
    graph [rankdir=TB, bgcolor="transparent"];
    node [shape=box, style="rounded,filled", fillcolor="#263449", fontcolor="white", color="#7C9CCB"];
    edge [color="#9CA3AF"];

    A [label="Original String: Java"];
    B [label="concat(\\" Programming\\")"];
    C [label="New Result String"];
    D [label="StringBuilder"];
    E [label="append() modifies builder"];

    A -> B;
    B -> C;
    D -> E;
}""",
        "related": [
            ("Introduction to Strings", "strings_intro"),
            ("String Methods", "string_methods"),
            ("String Comparison", "string_comparison"),
            ("StringBuffer", "stringbuffer"),
            ("StringBuilder", "stringbuilder")
        ],
        "exam_points": [
            "String is immutable.",
            "A String variable can be reassigned.",
            "String methods return results without modifying the original String.",
            "String Pool sharing is safe because String is immutable.",
            "String is commonly used as a HashMap key.",
            "Immutable content can be shared safely between threads.",
            "StringBuilder is mutable.",
            "StringBuffer is mutable and has synchronized methods.",
            "Repeated String concatenation can create intermediate results.",
            "Use a mutable buffer for repeated text modifications."
        ]
    }
}
