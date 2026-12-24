
NOTES = {
    "stringbuffer": {
        "title": "StringBuffer in Java",
        "unit": "Unit II — Object-Oriented Programming",
        "sections": [
            {
                "heading": "1. Introduction to StringBuffer",
                "body": """
`StringBuffer` is a predefined class in Java used to create mutable sequences of characters.

Unlike String, StringBuffer objects can be modified without creating a new object for every change.

It belongs to the `java.lang` package.

Example:

```java
StringBuffer sb = new StringBuffer("Java");
sb.append(" Programming");

System.out.println(sb);
```

Output:

```text
Java Programming
```

Important features:

- Mutable character sequence.
- Thread-safe because its methods are synchronized.
- Provides methods to append, insert, delete and replace text.
- Its capacity can grow automatically.
"""
            },
            {
                "heading": "2. Creating StringBuffer Objects",
                "body": """
There are several ways to create a StringBuffer.

**1. Empty StringBuffer**

```java
StringBuffer sb = new StringBuffer();
```

Default capacity is 16 characters.

**2. StringBuffer with initial capacity**

```java
StringBuffer sb = new StringBuffer(50);
```

Initial capacity is 50.

**3. StringBuffer with initial String**

```java
StringBuffer sb = new StringBuffer("Java");
```

Initial capacity is:

Length of String + 16

For example, "Java" has length 4, so capacity is 20.
"""
            },
            {
                "heading": "3. Capacity and Length",
                "body": """
**length()** returns the number of characters currently stored.

**capacity()** returns the amount of character storage available before expansion is required.

```java
StringBuffer sb = new StringBuffer("Java");

System.out.println(sb.length());
System.out.println(sb.capacity());
```

Output:

```text
4
20
```

Important difference:

| length() | capacity() |
|---|---|
| Current character count | Available storage |
| Changes when content changes | Changes when capacity expands |
| Initially 0 for empty buffer | Initially 16 for default constructor |
"""
            },
            {
                "heading": "4. append() Method",
                "body": """
The `append()` method adds data at the end of the existing StringBuffer.

```java
StringBuffer sb = new StringBuffer("Hello");

sb.append(" Java");
sb.append(123);

System.out.println(sb);
```

Output:

```text
Hello Java123
```

It can append Strings, characters, numbers, booleans and other supported types.

The method returns the same StringBuffer object, allowing method chaining.
"""
            },
            {
                "heading": "5. insert() Method",
                "body": """
The `insert()` method inserts data at a specified index.

Syntax:

```java
buffer.insert(index, value);
```

Example:

```java
StringBuffer sb = new StringBuffer("Jvaa");

sb.insert(1, "a");

System.out.println(sb);
```

Output:

```text
Javaa
```

Correct example:

```java
StringBuffer sb = new StringBuffer("Jva");
sb.insert(1, "a");

System.out.println(sb);
```

Output:

```text
Java
```

Index must be between 0 and length inclusive.
"""
            },
            {
                "heading": "6. delete() and deleteCharAt()",
                "body": """
**delete(start, end)** removes characters from start index to end index - 1.

```java
StringBuffer sb = new StringBuffer("Programming");

sb.delete(0, 3);

System.out.println(sb);
```

Output:

```text
gramming
```

**deleteCharAt(index)** removes one character.

```java
StringBuffer sb = new StringBuffer("Java");

sb.deleteCharAt(1);

System.out.println(sb);
```

Output:

```text
Jva
```
"""
            },
            {
                "heading": "7. replace() Method",
                "body": """
The `replace()` method replaces characters within a specified range.

Syntax:

```java
buffer.replace(start, end, replacement);
```

Example:

```java
StringBuffer sb = new StringBuffer("Hello Java");

sb.replace(6, 10, "World");

System.out.println(sb);
```

Output:

```text
Hello World
```

The end index is excluded.
"""
            },
            {
                "heading": "8. reverse() Method",
                "body": """
The `reverse()` method reverses the character sequence.

```java
StringBuffer sb = new StringBuffer("JAVA");

sb.reverse();

System.out.println(sb);
```

Output:

```text
AVAJ
```

It modifies the same StringBuffer object.
"""
            },
            {
                "heading": "9. charAt() and setCharAt()",
                "body": """
`charAt(index)` returns the character at the specified index.

`setCharAt(index, character)` replaces the character at that index.

```java
StringBuffer sb = new StringBuffer("Java");

System.out.println(sb.charAt(0));

sb.setCharAt(0, 'L');

System.out.println(sb);
```

Output:

```text
J
Lava
```
"""
            },
            {
                "heading": "10. ensureCapacity() and setLength()",
                "body": """
**ensureCapacity(minimumCapacity)** ensures that the buffer has at least the requested capacity.

```java
StringBuffer sb = new StringBuffer();

sb.ensureCapacity(50);

System.out.println(sb.capacity());
```

The capacity will be at least 50.

**setLength(newLength)** changes the current character sequence length.

```java
StringBuffer sb = new StringBuffer("Java");

sb.setLength(2);

System.out.println(sb);
```

Output:

```text
Ja
```

If the new length is greater than the existing length, additional positions contain null characters (`\\u0000`).
"""
            },
            {
                "heading": "11. StringBuffer and Thread Safety",
                "body": """
StringBuffer methods are synchronized.

This means that individual synchronized method calls are protected against simultaneous execution by multiple threads on the same object.

Advantages:

- Useful when multiple threads share a mutable buffer.
- Helps protect individual operations.

Limitations:

- Synchronization adds some overhead.
- Multiple method calls together are not automatically one atomic operation.
- Thread safety does not automatically guarantee application-level correctness.

For single-threaded String modification, StringBuilder is generally preferred.
"""
            },
            {
                "heading": "12. String vs StringBuffer",
                "body": """
| Feature | String | StringBuffer |
|---|---|---|
| Mutability | Immutable | Mutable |
| Modification | Creates a result String | Modifies buffer |
| Thread safety | Immutable content | Synchronized methods |
| Performance for repeated changes | Often less efficient | Generally more efficient |
| Common use | Fixed text | Shared mutable text |

StringBuffer is useful when text changes frequently and synchronized operations are needed.
"""
            },
            {
                "heading": "13. Important Exam Points",
                "body": """
- StringBuffer is mutable.
- StringBuffer belongs to java.lang.
- Default capacity is 16.
- String constructor capacity = string length + 16.
- append() adds content at the end.
- insert() adds content at an index.
- delete() removes a range.
- deleteCharAt() removes one character.
- reverse() reverses content.
- capacity() returns storage capacity.
- length() returns current character count.
- StringBuffer methods are synchronized.
"""
            }
        ],
        "code": """public class Main {
    public static void main(String[] args) {
        StringBuffer sb = new StringBuffer("Java");

        System.out.println("Original: " + sb);
        System.out.println("Length: " + sb.length());
        System.out.println("Capacity: " + sb.capacity());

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
    }
}""",
        "output": """Original: Java
Length: 4
Capacity: 20
Append: Java Programming
Insert: Java Language Programming
Replace: Python Language Programming
Delete: Language Programming
Reverse: gnimmargorP egaugnaL""",
        "diagram": """digraph StringBuffer {
    graph [rankdir=TB, bgcolor="transparent"];
    node [shape=box, style="rounded,filled", fillcolor="#263449", fontcolor="white", color="#7C9CCB"];
    edge [color="#9CA3AF"];
    A [label="Create StringBuffer"];
    B [label="append()"];
    C [label="insert()"];
    D [label="delete() / replace()"];
    E [label="reverse()"];
    F [label="Modified Buffer"];
    A -> B -> C -> D -> E -> F;
}""",
        "related": [
            ("String Introduction", "strings_intro"),
            ("String Methods", "string_methods"),
            ("String Immutability", "string_immutability"),
            ("StringBuilder", "stringbuilder")
        ],
        "exam_points": [
            "StringBuffer is mutable.",
            "Default capacity is 16.",
            "StringBuffer(String) capacity is length + 16.",
            "append() adds at the end.",
            "insert() inserts at a specified position.",
            "delete() uses an exclusive end index.",
            "reverse() reverses the sequence.",
            "StringBuffer methods are synchronized.",
            "capacity() and length() are different."
        ]
    }
}
