
NOTES = {
    "stringbuilder": {
        "title": "StringBuilder in Java",
        "unit": "Unit II — Object-Oriented Programming",
        "sections": [
            {
                "heading": "1. Introduction to StringBuilder",
                "body": """
StringBuilder is a predefined Java class used to create mutable sequences of characters.

It is similar to StringBuffer, but its methods are not synchronized.

Therefore, StringBuilder is generally preferred for repeated String modifications in a single-threaded situation.

Example:

```java
StringBuilder sb = new StringBuilder("Java");

sb.append(" Programming");

System.out.println(sb);
```

Output:

```text
Java Programming
```
"""
            },
            {
                "heading": "2. Creating StringBuilder Objects",
                "body": """
**Default constructor:**

```java
StringBuilder sb = new StringBuilder();
```

Default capacity = 16.

**Capacity constructor:**

```java
StringBuilder sb = new StringBuilder(50);
```

Initial capacity = 50.

**String constructor:**

```java
StringBuilder sb = new StringBuilder("Hello");
```

Initial capacity = 5 + 16 = 21.
"""
            },
            {
                "heading": "3. Important StringBuilder Methods",
                "body": """
StringBuilder provides many methods for modifying character sequences.

| Method | Description |
|---|---|
| append() | Adds content at the end |
| insert() | Inserts content at an index |
| delete() | Deletes a range |
| deleteCharAt() | Deletes one character |
| replace() | Replaces a range |
| reverse() | Reverses the sequence |
| charAt() | Returns a character |
| setCharAt() | Changes a character |
| length() | Returns current length |
| capacity() | Returns available capacity |
| ensureCapacity() | Ensures minimum capacity |
| setLength() | Changes sequence length |
| substring() | Returns a String |
| indexOf() | Finds the first occurrence |
| lastIndexOf() | Finds the last occurrence |
"""
            },
            {
                "heading": "4. append() and insert()",
                "body": """
**append():**

```java
StringBuilder sb = new StringBuilder("Hello");

sb.append(" Java");

System.out.println(sb);
```

Output:

```text
Hello Java
```

**insert():**

```java
StringBuilder sb = new StringBuilder("Jva");

sb.insert(1, "a");

System.out.println(sb);
```

Output:

```text
Java
```

Both methods modify the existing builder.
"""
            },
            {
                "heading": "5. delete() and replace()",
                "body": """
**delete():**

```java
StringBuilder sb = new StringBuilder("Hello World");

sb.delete(5, 11);

System.out.println(sb);
```

Output:

```text
Hello
```

**replace():**

```java
StringBuilder sb = new StringBuilder("Hello Java");

sb.replace(6, 10, "World");

System.out.println(sb);
```

Output:

```text
Hello World
```

The end index is exclusive.
"""
            },
            {
                "heading": "6. reverse() Method",
                "body": """
The reverse() method reverses the current character sequence.

```java
StringBuilder sb = new StringBuilder("12345");

sb.reverse();

System.out.println(sb);
```

Output:

```text
54321
```
"""
            },
            {
                "heading": "7. StringBuilder Capacity",
                "body": """
The default capacity is 16.

For a String constructor, initial capacity is:

String length + 16

When more capacity is required, the buffer grows automatically.

The usual growth formula is:

```text
New capacity = Old capacity * 2 + 2
```

Example:

```java
StringBuilder sb = new StringBuilder();

System.out.println(sb.capacity());

sb.append("Java Programming");

System.out.println(sb.length());
System.out.println(sb.capacity());
```

Output:

```text
16
16
16
```

The capacity remains 16 because the current content fits.
"""
            },
            {
                "heading": "8. StringBuilder vs StringBuffer",
                "body": """
| Feature | StringBuilder | StringBuffer |
|---|---|---|
| Mutable | Yes | Yes |
| Methods synchronized | No | Yes |
| Thread safety | Not thread-safe | Synchronized methods |
| Performance | Usually faster for single-thread use | Synchronization overhead |
| Introduced | Java 5 | Java 1.0 |

Use StringBuilder when one thread modifies a character sequence.

Use StringBuffer when multiple threads share the same mutable buffer and synchronized methods are appropriate.

Neither class automatically makes a sequence of multiple operations atomic.
"""
            },
            {
                "heading": "9. StringBuilder vs String",
                "body": """
| String | StringBuilder |
|---|---|
| Immutable | Mutable |
| Uses String objects | Uses a mutable buffer |
| Repeated concatenation may create many objects | Repeated append modifies the buffer |
| Suitable for fixed text | Suitable for changing text |

Example:

```java
StringBuilder sb = new StringBuilder("Java");

sb.append(" Language");

System.out.println(sb);
```
"""
            },
            {
                "heading": "10. Converting StringBuilder to String",
                "body": """
The toString() method converts a StringBuilder into a String.

```java
StringBuilder sb = new StringBuilder("Java");

String result = sb.toString();

System.out.println(result);
```

Output:

```text
Java
```

The returned String is immutable.
"""
            },
            {
                "heading": "11. Important Exam Points",
                "body": """
- StringBuilder is mutable.
- It was introduced in Java 5.
- Its methods are not synchronized.
- Default capacity is 16.
- append() adds text.
- insert() inserts text.
- reverse() reverses the sequence.
- toString() returns a String.
- StringBuilder is generally faster than StringBuffer in single-threaded modification.
"""
            }
        ],
        "code": """public class Main {
    public static void main(String[] args) {
        StringBuilder sb = new StringBuilder("Java");

        System.out.println("Original: " + sb);

        sb.append(" Programming");
        System.out.println("Append: " + sb);

        sb.insert(4, " Language");
        System.out.println("Insert: " + sb);

        sb.replace(0, 4, "Python");
        System.out.println("Replace: " + sb);

        sb.delete(0, 7);
        System.out.println("Delete: " + sb);

        sb.reverse();
        System.out.println("Reverse: " + sb);

        String result = sb.toString();
        System.out.println("String: " + result);
    }
}""",
        "output": """Original: Java
Append: Java Programming
Insert: Java Language Programming
Replace: Python Language Programming
Delete: Language Programming
Reverse: gnimmargorP egaugnaL
String: gnimmargorP egaugnaL""",
        "diagram": """digraph StringBuilder {
    graph [rankdir=TB, bgcolor="transparent"];
    node [shape=box, style="rounded,filled", fillcolor="#263449", fontcolor="white", color="#7C9CCB"];
    edge [color="#9CA3AF"];
    A [label="Create StringBuilder"];
    B [label="append()"];
    C [label="insert()"];
    D [label="replace() / delete()"];
    E [label="reverse()"];
    F [label="toString()"];
    A -> B -> C -> D -> E -> F;
}""",
        "related": [
            ("String Introduction", "strings_intro"),
            ("StringBuffer", "stringbuffer"),
            ("Wrapper Classes", "wrapper_classes")
        ],
        "exam_points": [
            "StringBuilder was introduced in Java 5.",
            "StringBuilder is mutable.",
            "Its methods are not synchronized.",
            "Default capacity is 16.",
            "StringBuilder is generally preferred for single-threaded modifications.",
            "toString() converts StringBuilder into String.",
            "StringBuilder is not thread-safe."
        ]
    }
}
