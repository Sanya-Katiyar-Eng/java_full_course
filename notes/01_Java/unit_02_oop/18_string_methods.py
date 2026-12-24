
NOTES = {
    "string_methods": {
        "title": "String Methods in Java",
        "unit": "Unit II — Object-Oriented Programming",
        "sections": [
            {
                "heading": "1. Introduction",
                "body": """
Java String provides many built-in methods for processing and manipulating text.

String methods do not modify the original String because String is immutable. Methods that transform text return a result String.
"""
            },
            {
                "heading": "2. length()",
                "body": """
Returns the number of UTF-16 code units.

```java
String s = "Programming";
System.out.println(s.length());
```

Output:

```text
11
```
"""
            },
            {
                "heading": "3. charAt()",
                "body": """
Returns the character at a specified index.

Syntax:

```java
str.charAt(index);
```

Example:

```java
String s = "JAVA";

System.out.println(s.charAt(0));
System.out.println(s.charAt(2));
```

Output:

```text
J
V
```

Invalid indexes cause StringIndexOutOfBoundsException.
"""
            },
            {
                "heading": "4. substring()",
                "body": """
Extracts a part of a String.

Two forms:

```java
substring(beginIndex);
substring(beginIndex, endIndex);
```

Example:

```java
String s = "Programming";

System.out.println(s.substring(3));
System.out.println(s.substring(0, 7));
```

Output:

```text
gramming
Program
```

The starting index is included, while the ending index is excluded.
"""
            },
            {
                "heading": "5. toUpperCase() and toLowerCase()",
                "body": """
Convert text to uppercase or lowercase.

```java
String s = "Java Programming";

System.out.println(s.toUpperCase());
System.out.println(s.toLowerCase());
```

Output:

```text
JAVA PROGRAMMING
java programming
```

These methods return new String values and may use locale-sensitive casing rules.
"""
            },
            {
                "heading": "6. trim() and strip()",
                "body": """
Both remove whitespace at the beginning and end of a String.

`trim()` removes characters whose code points are at most U+0020.

`strip()` uses Java's Unicode-aware whitespace definition.

```java
String s = "   Java   ";

System.out.println(s.trim());
System.out.println(s.strip());
```

Output:

```text
Java
Java
```

`strip()` was introduced in Java 11.
"""
            },
            {
                "heading": "7. isEmpty() and isBlank()",
                "body": """
`isEmpty()` checks whether the String length is zero.

`isBlank()` checks whether the String is empty or contains only whitespace characters as defined by Character.isWhitespace().

```java
String a = "";
String b = "   ";

System.out.println(a.isEmpty());
System.out.println(b.isEmpty());
System.out.println(b.isBlank());
```

Output:

```text
true
false
true
```

`isBlank()` was introduced in Java 11.
"""
            },
            {
                "heading": "8. contains()",
                "body": """
Checks whether a sequence of characters occurs in a String.

```java
String s = "Java Programming";

System.out.println(s.contains("Java"));
System.out.println(s.contains("Python"));
```

Output:

```text
true
false
```

The method returns a boolean value.
"""
            },
            {
                "heading": "9. startsWith() and endsWith()",
                "body": """
`startsWith()` checks the beginning of a String.

`endsWith()` checks the ending.

```java
String s = "JavaProgramming";

System.out.println(s.startsWith("Java"));
System.out.println(s.endsWith("ing"));
```

Output:

```text
true
true
```
"""
            },
            {
                "heading": "10. indexOf()",
                "body": """
Returns the index of the first occurrence of a character or substring.

Returns -1 if no match is found.

```java
String s = "Java Programming";

System.out.println(s.indexOf('a'));
System.out.println(s.indexOf("Program"));
System.out.println(s.indexOf('z'));
```

Output:

```text
1
5
-1
```

The method also supports a starting index.
"""
            },
            {
                "heading": "11. lastIndexOf()",
                "body": """
Returns the index of the last occurrence.

```java
String s = "banana";

System.out.println(s.lastIndexOf('a'));
```

Output:

```text
5
```

It can be useful for locating the final occurrence of a character or substring.
"""
            },
            {
                "heading": "12. replace()",
                "body": """
Replaces matching characters or character sequences.

```java
String s = "Java Programming";

System.out.println(s.replace('a', 'o'));
System.out.println(s.replace("Java", "Python"));
```

Output:

```text
Jovo Progromming
Python Programming
```

The original String remains unchanged.
"""
            },
            {
                "heading": "13. replaceAll() and replaceFirst()",
                "body": """
These methods use regular expressions.

`replaceAll()` replaces all matching substrings.

`replaceFirst()` replaces the first matching substring.

```java
String s = "cat bat rat";

System.out.println(s.replaceAll("[a-z]at", "dog"));
System.out.println(s.replaceFirst("[a-z]at", "dog"));
```

Output:

```text
dog dog dog
dog bat rat
```

For literal replacement without regular-expression interpretation, use replace().
"""
            },
            {
                "heading": "14. split()",
                "body": """
Splits a String using a regular-expression delimiter.

```java
String s = "Java,Python,C++";

String[] languages = s.split(",");

for (String language : languages) {
    System.out.println(language);
}
```

Output:

```text
Java
Python
C++
```

Important: The delimiter is a regular expression. Special characters such as a dot must be escaped when used as a literal separator.
"""
            },
            {
                "heading": "15. join()",
                "body": """
String.join() combines multiple values using a delimiter.

```java
String result = String.join("-", "Java", "Python", "C++");

System.out.println(result);
```

Output:

```text
Java-Python-C++
```

It is a static method of String.
"""
            },
            {
                "heading": "16. concat()",
                "body": """
concat() appends another String.

```java
String a = "Hello";
String b = a.concat(" Java");

System.out.println(b);
```

Output:

```text
Hello Java
```

Unlike the + operator, concat() expects another String argument.
"""
            },
            {
                "heading": "17. compareTo()",
                "body": """
compareTo() compares two Strings lexicographically.

It returns:

- A negative integer if the first String is lexicographically smaller.
- Zero if both contents are equal.
- A positive integer if the first String is lexicographically greater.

```java
System.out.println("Apple".compareTo("Banana"));
System.out.println("Java".compareTo("Java"));
System.out.println("Zoo".compareTo("Apple"));
```

Output:

```text
-1
0
25
```

The exact result is based on the first differing UTF-16 code unit or the difference in lengths, so only the sign should generally be relied on.
"""
            },
            {
                "heading": "18. toCharArray()",
                "body": """
Converts a String into a new character array.

```java
String s = "Java";

char[] arr = s.toCharArray();

for (char ch : arr) {
    System.out.println(ch);
}
```

Output:

```text
J
a
v
a
```

The returned array can be modified independently.
"""
            },
            {
                "heading": "19. getBytes()",
                "body": """
Converts a String into bytes using a character encoding.

```java
import java.nio.charset.StandardCharsets;

String s = "Java";

byte[] data = s.getBytes(StandardCharsets.UTF_8);
```

Using an explicit charset is recommended for predictable encoding.

Avoid relying on the platform default charset when data is exchanged between systems.
"""
            },
            {
                "heading": "20. format()",
                "body": """
String.format() creates formatted text.

```java
String name = "Sanya";
int marks = 95;

String result = String.format(
    "Name: %s, Marks: %d",
    name,
    marks
);

System.out.println(result);
```

Output:

```text
Name: Sanya, Marks: 95
```

Common format specifiers:

| Specifier | Meaning |
|---|---|
| %s | String |
| %d | Integer |
| %f | Floating-point |
| %c | Character |
| %b | Boolean |
| %n | Platform-specific line separator |
"""
            },
            {
                "heading": "21. repeat()",
                "body": """
repeat() returns a String repeated a specified number of times.

```java
System.out.println("Java ".repeat(3));
```

Output:

```text
Java Java Java
```

The repeat() method was introduced in Java 11.
"""
            },
            {
                "heading": "22. matches()",
                "body": """
matches() checks whether the entire String matches a regular expression.

```java
String s = "12345";

System.out.println(s.matches("\\\\d+"));
```

Output:

```text
true
```

The entire String must match the pattern, not just a portion.
"""
            },
            {
                "heading": "23. Method Summary",
                "body": """
| Method | Purpose |
|---|---|
| length() | Returns length |
| charAt() | Character at index |
| substring() | Extracts substring |
| indexOf() | First occurrence |
| lastIndexOf() | Last occurrence |
| contains() | Checks sequence |
| startsWith() | Checks prefix |
| endsWith() | Checks suffix |
| replace() | Replaces literal text |
| replaceAll() | Regex replacement |
| split() | Splits using regex |
| join() | Joins values |
| trim() | Removes basic edge whitespace |
| strip() | Removes Unicode whitespace |
| isEmpty() | Checks zero length |
| isBlank() | Checks empty or whitespace-only |
| toCharArray() | Converts to char array |
| compareTo() | Lexicographic comparison |
"""
            },
            {
                "heading": "24. Important Exam Points",
                "body": """
- String indexes start at zero.
- substring(begin, end) excludes end.
- indexOf() returns -1 when no match exists.
- split() uses a regular expression.
- replaceAll() uses a regular expression.
- equals() compares contents.
- compareTo() performs lexicographical comparison.
- isEmpty() and isBlank() are different.
- strip() and isBlank() were introduced in Java 11.
- String methods do not modify the original String.
"""
            }
        ],
        "code": """public class Main {
    public static void main(String[] args) {
        String s = "  Java Programming  ";

        System.out.println("Original: [" + s + "]");
        System.out.println("Length: " + s.length());
        System.out.println("Trim: [" + s.trim() + "]");
        System.out.println("Uppercase: " + s.toUpperCase());
        System.out.println("Substring: " + s.substring(2, 6));
        System.out.println("Contains Java: " + s.contains("Java"));
        System.out.println("Index of P: " + s.indexOf('P'));

        String[] words = "Java,Python,C++".split(",");

        for (String word : words) {
            System.out.println(word);
        }

        System.out.println("Repeat: " + "Hi ".repeat(2));
    }
}""",
        "output": """Original: [  Java Programming  ]
Length: 20
Trim: [Java Programming]
Uppercase:   JAVA PROGRAMMING  
Substring: Java
Contains Java: true
Index of P: 7
Java
Python
C++
Repeat: Hi Hi """,
        "diagram": """digraph StringMethods {
    graph [rankdir=TB, bgcolor="transparent"];
    node [shape=box, style="rounded,filled", fillcolor="#263449", fontcolor="white", color="#7C9CCB"];
    edge [color="#9CA3AF"];

    A [label="String"];
    B [label="Information Methods"];
    C [label="Search Methods"];
    D [label="Transformation Methods"];
    E [label="Conversion Methods"];

    A -> B;
    A -> C;
    A -> D;
    A -> E;
}""",
        "related": [
            ("Introduction to Strings", "strings_intro"),
            ("String Comparison", "string_comparison"),
            ("String Immutability", "string_immutability"),
            ("StringBuffer", "stringbuffer"),
            ("StringBuilder", "stringbuilder")
        ],
        "exam_points": [
            "length() returns the number of UTF-16 code units.",
            "charAt() returns a character at a valid index.",
            "substring() uses an exclusive ending index.",
            "indexOf() returns -1 when no match exists.",
            "replaceAll() and split() use regular expressions.",
            "trim() and strip() have different whitespace rules.",
            "isEmpty() checks length zero.",
            "isBlank() checks empty or whitespace-only content.",
            "compareTo() performs lexicographical comparison.",
            "String.join() is a static method.",
            "String.repeat() was introduced in Java 11.",
            "getBytes() should use an explicit charset when predictable encoding is needed."
        ]
    }
}
