
NOTES = {
    "decision": {
        "title": "Decision Making Statements",
        "unit": "Unit I — Java Fundamentals",
        "sections": [
            {
                "heading": "1. Introduction",
                "body": """
Decision-making statements allow a Java program to select different execution paths depending on conditions.

A condition generally evaluates to a boolean value: `true` or `false`.

Main decision-making constructs:

1. if statement
2. if-else statement
3. if-else-if ladder
4. Nested if
5. switch statement
6. Conditional (ternary) operator

The ternary operator was introduced in [Operators and Precedence](?note=operators).
"""
            },
            {
                "heading": "2. Simple if Statement",
                "body": """
The if statement executes a block only when its condition is true.

Syntax:

```java
if (condition) {
    // statements
}
```

Example:

```java
int age = 20;

if (age >= 18) {
    System.out.println("Eligible to vote");
}
```

Output:

```text
Eligible to vote
```

If the condition is false, the block is skipped.
"""
            },
            {
                "heading": "3. if-else Statement",
                "body": """
The if-else statement selects one of two blocks.

Syntax:

```java
if (condition) {
    // true block
} else {
    // false block
}
```

Example:

```java
int number = 7;

if (number % 2 == 0) {
    System.out.println("Even");
} else {
    System.out.println("Odd");
}
```

Output:

```text
Odd
```
"""
            },
            {
                "heading": "4. if-else-if Ladder",
                "body": """
Used when multiple conditions need to be checked in sequence.

Example:

```java
int marks = 75;

if (marks >= 90) {
    System.out.println("Grade A");
} else if (marks >= 75) {
    System.out.println("Grade B");
} else if (marks >= 60) {
    System.out.println("Grade C");
} else {
    System.out.println("Grade D");
}
```

Output:

```text
Grade B
```

Java checks conditions from top to bottom. The first true branch executes, and the remaining branches are skipped.
"""
            },
            {
                "heading": "5. Nested if Statement",
                "body": """
An if statement placed inside another if statement is called a nested if.

Example:

```java
int age = 20;
boolean hasID = true;

if (age >= 18) {
    if (hasID) {
        System.out.println("Entry allowed");
    }
}
```

Output:

```text
Entry allowed
```

Nested if statements are useful when one condition must be checked only after another condition is satisfied.
"""
            },
            {
                "heading": "6. switch Statement",
                "body": """
The switch statement selects a branch based on the value of an expression.

Traditional syntax:

```java
switch (expression) {
    case value1:
        // statements
        break;

    case value2:
        // statements
        break;

    default:
        // default statements
}
```

Example:

```java
int day = 2;

switch (day) {
    case 1:
        System.out.println("Monday");
        break;

    case 2:
        System.out.println("Tuesday");
        break;

    default:
        System.out.println("Invalid day");
}
```

Output:

```text
Tuesday
```

**What does break do?**

It terminates the switch statement. Without a break in traditional colon-style cases, execution may continue into subsequent cases. This is called fall-through.
"""
            },
            {
                "heading": "7. Supported switch Types",
                "body": """
Traditional switch statements support:

- byte
- short
- char
- int
- Their corresponding wrapper types
- enum types
- String

They do not directly support long, float, double or boolean as traditional switch selector types.

Modern Java also supports pattern matching in switch, with additional rules depending on the Java version.
"""
            },
            {
                "heading": "8. Modern Switch Expressions",
                "body": """
Modern Java supports switch expressions, which can return a value.

Example:

```java
int day = 2;

String result = switch (day) {
    case 1 -> "Monday";
    case 2 -> "Tuesday";
    case 3 -> "Wednesday";
    default -> "Other day";
};

System.out.println(result);
```

Output:

```text
Tuesday
```

The arrow form does not have the traditional fall-through behaviour.

A switch expression must produce a value for all possible cases, commonly by using a default branch.
"""
            },
            {
                "heading": "9. Difference Between if-else and switch",
                "body": """
| if-else | switch |
|---|---|
| Supports complex boolean conditions | Selects based on supported selector values |
| Can test ranges | Traditional cases test constant values |
| Suitable for multiple logical conditions | Suitable for fixed alternatives |
| Uses conditions | Uses case labels |

Use if-else for conditions such as `marks >= 80`.

Use switch for fixed alternatives such as menu choices or day numbers.
"""
            },
            {
                "heading": "10. Common Mistakes",
                "body": """
1. Using `=` instead of `==` for equality comparison.
2. Forgetting braces and misunderstanding which statement belongs to a branch.
3. Forgetting `break` in traditional switch cases when fall-through is not intended.
4. Writing duplicate case labels.
5. Forgetting the default branch when a fallback is needed.
6. Using a non-boolean expression as an if condition. Java does not treat integers as true or false.
7. Placing conditions in the wrong order in an if-else-if ladder.
"""
            }
        ],
        "code": """public class Main {
    public static void main(String[] args) {

        int marks = 82;

        if (marks >= 90) {
            System.out.println("Grade A");
        } else if (marks >= 75) {
            System.out.println("Grade B");
        } else if (marks >= 60) {
            System.out.println("Grade C");
        } else {
            System.out.println("Grade D");
        }

        int choice = 2;

        switch (choice) {
            case 1:
                System.out.println("Add");
                break;
            case 2:
                System.out.println("Subtract");
                break;
            default:
                System.out.println("Invalid choice");
        }
    }
}""",
        "output": """Grade B
Subtract""",
        "diagram": """digraph Decision {
    rankdir=TB;
    node [shape=box, style="rounded,filled", fillcolor="#E8F0FE"];
    A [label="Condition"];
    B [label="True"];
    C [label="False"];
    D [label="Execute if block"];
    E [label="Execute else block"];
    F [label="Continue program"];
    A -> B [label="true"];
    A -> C [label="false"];
    B -> D;
    C -> E;
    D -> F;
    E -> F;
}""",
        "related": [
            ("Operators and Precedence", "operators"),
            ("Variables", "variables"),
            ("Loops in Java", "loops"),
            ("Jump Statements", "jump")
        ],
        "exam_points": [
            "An if condition must evaluate to boolean.",
            "The first true branch of an if-else-if ladder executes.",
            "Nested if means an if statement inside another if.",
            "Traditional switch supports byte, short, char, int, enum and String selectors.",
            "Traditional switch does not directly support long, float, double or boolean.",
            "break prevents unintended fall-through in traditional switch.",
            "default executes when no matching case is selected.",
            "Modern switch expressions can return values.",
            "Arrow-style switch cases do not fall through."
        ]
    }
}
