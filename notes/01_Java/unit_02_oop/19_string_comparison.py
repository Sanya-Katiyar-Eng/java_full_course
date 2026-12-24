
NOTES = {
    "string_comparison": {
        "title": "String Comparison in Java",
        "unit": "Unit II — Object-Oriented Programming",
        "sections": [
            {
                "heading": "1. Introduction to String Comparison",
                "body": """
String comparison means checking whether two Strings are equal or determining their lexicographical order.

Java provides several approaches:

1. `==`
2. `equals()`
3. `equalsIgnoreCase()`
4. `compareTo()`
5. `compareToIgnoreCase()`
6. `contentEquals()`
7. `regionMatches()`

These approaches do not all perform the same type of comparison.
"""
            },
            {
                "heading": "2. Using the == Operator",
                "body": """
The `==` operator compares references when used with String objects.

It checks whether both variables refer to the same object.

```java
String a = "Java";
String b = "Java";
String c = new String("Java");

System.out.println(a == b);
System.out.println(a == c);
```

Output:

```text
true
false
```

String literals are interned, so a and b can refer to the same pooled object.

Do not use == when you want to compare String contents.
"""
            },
            {
                "heading": "3. Using equals()",
                "body": """
equals() compares String contents.

```java
String a = "Java";
String b = new String("Java");

System.out.println(a.equals(b));
```

Output:

```text
true
```

It is case-sensitive.

```java
System.out.println("Java".equals("JAVA"));
```

Output:

```text
false
```
"""
            },
            {
                "heading": "4. Using equalsIgnoreCase()",
                "body": """
This method compares String contents without considering case differences.

```java
String a = "Java";
String b = "JAVA";

System.out.println(a.equalsIgnoreCase(b));
```

Output:

```text
true
```

It does not perform locale-specific language collation.
"""
            },
            {
                "heading": "5. Using compareTo()",
                "body": """
compareTo() performs lexicographical comparison.

```java
String a = "Apple";
String b = "Banana";

System.out.println(a.compareTo(b));
```

Output:

```text
-1
```

Meaning:

- Negative: first String is smaller.
- Zero: both are equal.
- Positive: first String is greater.

The numeric result is based on the first differing UTF-16 code unit, or the length difference when one String is a prefix of the other.
"""
            },
            {
                "heading": "6. Using compareToIgnoreCase()",
                "body": """
This method compares Strings lexicographically while ignoring case differences.

```java
String a = "java";
String b = "JAVA";

System.out.println(a.compareToIgnoreCase(b));
```

Output:

```text
0
```

It is useful for case-insensitive sorting or ordering.
"""
            },
            {
                "heading": "7. Using contentEquals()",
                "body": """
contentEquals() checks whether a String has the same content as a StringBuffer or another CharSequence.

```java
String s = "Java";
StringBuilder builder = new StringBuilder("Java");

System.out.println(s.contentEquals(builder));
```

Output:

```text
true
```

This compares character content, not object identity.
"""
            },
            {
                "heading": "8. Using regionMatches()",
                "body": """
regionMatches() compares selected regions of two Strings.

Example:

```java
String a = "JavaProgramming";
String b = "Programming";

System.out.println(a.regionMatches(4, b, 0, 11));
```

Output:

```text
true
```

The first argument is the starting index in the first String. The second is the starting index in the second String. The last argument is the number of characters to compare.

An overload also supports case-insensitive region comparison.
"""
            },
            {
                "heading": "9. Null-Safe String Comparison",
                "body": """
Calling equals() on a null reference causes NullPointerException.

Unsafe:

```java
String a = null;
String b = "Java";

// a.equals(b); // NullPointerException
```

Safer approach:

```java
System.out.println("Java".equals(a));
```

Or use Objects.equals():

```java
import java.util.Objects;

System.out.println(Objects.equals(a, b));
```

Objects.equals() handles null references safely.
"""
            },
            {
                "heading": "10. Case-Sensitive vs Case-Insensitive",
                "body": """
Case-sensitive comparison treats uppercase and lowercase letters as different.

```java
"Java".equals("JAVA"); // false
```

Case-insensitive comparison ignores case differences.

```java
"Java".equalsIgnoreCase("JAVA"); // true
```

Choose the method based on the requirements of the application.
"""
            },
            {
                "heading": "11. Lexicographical Comparison",
                "body": """
Lexicographical comparison compares Strings character by character.

Example:

```java
System.out.println("Apple".compareTo("Application"));
```

The first differing UTF-16 code units determine the result.

If one String is a prefix of the other, the shorter String is considered smaller.

Example:

```java
System.out.println("App".compareTo("Apple"));
```

The result is negative.
"""
            },
            {
                "heading": "12. String Comparison and Unicode",
                "body": """
Java's basic String comparison methods work with UTF-16 code units.

They are not the same as language-aware dictionary ordering.

For locale-sensitive sorting, use `java.text.Collator`.

Example:

```java
import java.text.Collator;
import java.util.Locale;

Collator collator = Collator.getInstance(Locale.ENGLISH);

int result = collator.compare("apple", "Banana");
```

Collator supports language-sensitive comparison rules.
"""
            },
            {
                "heading": "13. String Comparison in Sorting",
                "body": """
Strings can be sorted alphabetically using compareTo().

```java
String[] names = {"Riya", "Aman", "Neha"};

java.util.Arrays.sort(names);

System.out.println(java.util.Arrays.toString(names));
```

Output:

```text
[Aman, Neha, Riya]
```

The default natural ordering of String is lexicographical and case-sensitive.
"""
            },
            {
                "heading": "14. Difference Between Comparison Methods",
                "body": """
| Method | What it compares |
|---|---|
| == | Object references |
| equals() | String content, case-sensitive |
| equalsIgnoreCase() | String content, ignoring case |
| compareTo() | Lexicographical order |
| compareToIgnoreCase() | Case-insensitive lexicographical order |
| contentEquals() | Character content |
| regionMatches() | Selected regions |

Important exam point: `==` and `equals()` are not interchangeable.
"""
            },
            {
                "heading": "15. Common Exam Traps",
                "body": """
**Question 1:**

```java
String a = "Java";
String b = "Java";

System.out.println(a == b);
```

Output: true, because identical literals are interned.

**Question 2:**

```java
String a = new String("Java");
String b = new String("Java");

System.out.println(a == b);
```

Output: false, because separate objects are created.

**Question 3:**

```java
System.out.println("Java".equals("java"));
```

Output: false, because equals() is case-sensitive.

**Question 4:**

```java
System.out.println("Java".compareTo("Java"));
```

Output: 0.
"""
            },
            {
                "heading": "16. Important Programming Questions",
                "body": """
1. Compare two Strings using equals().
2. Compare Strings using == and explain the result.
3. Compare Strings ignoring case.
4. Sort an array of Strings.
5. Find the lexicographically largest String.
6. Find the lexicographically smallest String.
7. Compare Strings safely when null values are possible.
8. Compare a String with StringBuilder using contentEquals().
9. Check whether two Strings contain equal regions.
10. Explain String Pool and reference comparison.
"""
            }
        ],
        "code": """import java.util.Objects;

public class Main {
    public static void main(String[] args) {
        String a = "Java";
        String b = "Java";
        String c = new String("Java");
        String d = "JAVA";

        System.out.println("a == b: " + (a == b));
        System.out.println("a == c: " + (a == c));
        System.out.println("a.equals(c): " + a.equals(c));
        System.out.println("a.equalsIgnoreCase(d): "
                + a.equalsIgnoreCase(d));

        System.out.println("a.compareTo(b): " + a.compareTo(b));
        System.out.println("a.compareToIgnoreCase(d): "
                + a.compareToIgnoreCase(d));

        String x = null;
        System.out.println("Null-safe comparison: "
                + Objects.equals(x, a));
    }
}""",
        "output": """a == b: true
a == c: false
a.equals(c): true
a.equalsIgnoreCase(d): true
a.compareTo(b): 0
a.compareToIgnoreCase(d): 0
Null-safe comparison: false""",
        "diagram": """digraph StringComparison {
    graph [rankdir=TB, bgcolor="transparent"];
    node [shape=box, style="rounded,filled", fillcolor="#263449", fontcolor="white", color="#7C9CCB"];
    edge [color="#9CA3AF"];

    A [label="Compare Two Strings"];
    B [label="Reference Comparison: =="];
    C [label="Content Comparison: equals()"];
    D [label="Case-Insensitive: equalsIgnoreCase()"];
    E [label="Ordering: compareTo()"];

    A -> B;
    A -> C;
    A -> D;
    A -> E;
}""",
        "related": [
            ("Introduction to Strings", "strings_intro"),
            ("String Methods", "string_methods"),
            ("String Immutability", "string_immutability"),
            ("StringBuffer", "stringbuffer"),
            ("StringBuilder", "stringbuilder")
        ],
        "exam_points": [
            "== compares object references.",
            "equals() compares String contents.",
            "equals() is case-sensitive.",
            "equalsIgnoreCase() ignores case differences.",
            "compareTo() returns negative, zero or positive values.",
            "compareTo() performs lexicographical comparison.",
            "contentEquals() compares character content.",
            "regionMatches() compares selected regions.",
            "Objects.equals() is null-safe.",
            "String natural ordering is case-sensitive.",
            "Collator supports locale-sensitive comparison."
        ]
    }
}
