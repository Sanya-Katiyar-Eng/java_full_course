
NOTES = {
    "regular_expressions": {
        "title": "Regular Expressions in Java",
        "sections": [
            {
                "heading": "1. Introduction to Regular Expressions",
                "content": """
A Regular Expression (Regex) is a pattern used to search,
match, validate or manipulate text.

Java provides regular expression support mainly through:
- java.util.regex.Pattern
- java.util.regex.Matcher

Common applications:
- Email format validation.
- Mobile number validation.
- Searching text.
- Replacing patterns.
- Splitting strings.
"""
            },
            {
                "heading": "2. Pattern and Matcher",
                "content": """
Pattern represents a compiled regular expression.
Matcher performs matching operations on input text.

Example:

```java
import java.util.regex.*;

class Main {
    public static void main(String[] args) {
        Pattern pattern = Pattern.compile("Java");
        Matcher matcher = pattern.matcher("I love Java");

        System.out.println(matcher.find());
    }
}
```

Output:
true

Important methods:
Pattern:
- compile()
- matches()

Matcher:
- find()
- matches()
- lookingAt()
- group()
- start()
- end()
- replaceAll()
"""
            },
            {
                "heading": "3. Basic Regex Characters",
                "content": """
Common regex symbols:

.       Any character except line terminators by default
^       Beginning of input
$       End of input
*       Zero or more repetitions
+       One or more repetitions
?       Zero or one repetition
{n}     Exactly n repetitions
{n,}    At least n repetitions
{n,m}   Between n and m repetitions

Example:
a+ matches one or more occurrences of a.
a* matches zero or more occurrences of a.
"""
            },
            {
                "heading": "4. Character Classes",
                "content": """
Character classes match one character from a specified set.

Examples:

[abc]       a, b or c
[a-z]       Lowercase letters
[A-Z]       Uppercase letters
[0-9]       Digits
[a-zA-Z]    Letters
[^0-9]      Any character except digits

Predefined character classes:

\\d  Digit
\\D  Non-digit
\\s  Whitespace
\\S  Non-whitespace
\\w  Word character
\\W  Non-word character

In Java string literals, backslashes must be escaped.

For example:
"\\d+" is written in Java source as "\\\\d+".
"""
            },
            {
                "heading": "5. Quantifiers",
                "content": """
Quantifiers specify how many times a pattern may occur.

*       Zero or more
+       One or more
?       Zero or one
{3}     Exactly three
{2,5}   Between two and five

Example:

```java
import java.util.regex.*;

class Main {
    public static void main(String[] args) {
        System.out.println(
            Pattern.matches("[0-9]{4}", "2026")
        );

        System.out.println(
            Pattern.matches("[0-9]{4}", "123")
        );
    }
}
```

Output:
true
false
"""
            },
            {
                "heading": "6. Pattern.matches()",
                "content": """
Pattern.matches() checks whether the entire input matches
the given regular expression.

Example:

```java
import java.util.regex.*;

class Main {
    public static void main(String[] args) {
        boolean result =
            Pattern.matches("[A-Z][a-z]+", "Java");

        System.out.println(result);
    }
}
```

Output:
true

Unlike Matcher.find(), Pattern.matches() checks the
whole input sequence.
"""
            },
            {
                "heading": "7. find(), matches() and lookingAt()",
                "content": """
find():
Searches for the next matching subsequence.

matches():
Checks whether the entire input region matches.

lookingAt():
Checks whether the beginning of the input region matches.

Example:

```java
import java.util.regex.*;

class Main {
    public static void main(String[] args) {
        Pattern p = Pattern.compile("Java");
        Matcher m = p.matcher("Java Programming");

        System.out.println(m.find());
        System.out.println(m.matches());
        System.out.println(m.lookingAt());
    }
}
```

Output:
true
false
true
"""
            },
            {
                "heading": "8. String Methods Using Regex",
                "content": """
String provides several regex-related methods.

split():
Splits a string using a regular expression.

replaceAll():
Replaces all matching substrings.

replaceFirst():
Replaces the first matching substring.

Example:

```java
class Main {
    public static void main(String[] args) {
        String text = "Java,Python,C";

        String[] languages = text.split(",");

        for (String language : languages) {
            System.out.println(language);
        }

        System.out.println(
            "Java123".replaceAll("[0-9]", "")
        );
    }
}
```

Output:
Java
Python
C
Java
"""
            },
            {
                "heading": "9. Groups and Alternation",
                "content": """
Parentheses create capturing groups.

Example:
(ab)+ matches one or more repetitions of "ab".

The | symbol represents alternation (OR).

Example:
Java|Python matches either Java or Python.

Example:

```java
import java.util.regex.*;

class Main {
    public static void main(String[] args) {
        Pattern p = Pattern.compile("(Java|Python)");
        Matcher m = p.matcher("I study Java");

        while (m.find()) {
            System.out.println(m.group());
        }
    }
}
```
"""
            },
            {
                "heading": "10. Important Exam Points",
                "content": """
- Regex means Regular Expression.
- Pattern represents a compiled regex.
- Matcher performs matching operations.
- find() searches for a matching subsequence.
- matches() checks the entire input region.
- lookingAt() checks the beginning of the input.
- \\d represents a digit.
- \\w represents a word character.
- + means one or more.
- * means zero or more.
- ? means zero or one.
- String.split() accepts a regex.
- Pattern and Matcher belong to java.util.regex.
"""
            }
        ],
        "related": [
            ("Strings", "strings"),
            ("Exception Handling", "exception_handling")
        ]
    }
}
