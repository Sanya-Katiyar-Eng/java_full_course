
NOTES = {
    "jump": {
        "title": "Jump Statements",
        "unit": "Unit I — Java Fundamentals",
        "sections": [
            {
                "heading": "1. Introduction",
                "body": """
Jump statements alter the normal sequential flow of program execution.

Java's main jump statements are:

1. break
2. continue
3. return

They are used in loops, switch statements and methods.
"""
            },
            {
                "heading": "2. break Statement",
                "body": """
The break statement terminates the nearest enclosing loop or switch statement.

Example:

```java
for (int i = 1; i <= 5; i++) {
    if (i == 3) {
        break;
    }

    System.out.println(i);
}
```

Output:

```text
1
2
```

When i becomes 3, the loop terminates immediately.
"""
            },
            {
                "heading": "3. continue Statement",
                "body": """
The continue statement skips the remaining statements in the current loop iteration and proceeds to the next iteration.

Example:

```java
for (int i = 1; i <= 5; i++) {
    if (i == 3) {
        continue;
    }

    System.out.println(i);
}
```

Output:

```text
1
2
4
5
```

The value 3 is skipped, but the loop continues.
"""
            },
            {
                "heading": "4. return Statement",
                "body": """
The return statement exits the current method.

It may return a value or return without a value from a void method.

**Returning a value:**

```java
static int add(int a, int b) {
    return a + b;
}
```

**Returning from a void method:**

```java
static void display(int number) {
    if (number < 0) {
        return;
    }

    System.out.println(number);
}
```

The return statement in the second example exits the method when the condition is true.
"""
            },
            {
                "heading": "5. Labeled break",
                "body": """
A labeled break terminates a specified enclosing labeled statement.

Example:

```java
outer:
for (int i = 1; i <= 3; i++) {

    for (int j = 1; j <= 3; j++) {

        if (i == 2 && j == 2) {
            break outer;
        }

        System.out.println(i + " " + j);
    }
}
```

Output:

```text
1 1
1 2
1 3
2 1
```

`break outer` exits the entire labeled outer loop, not just the inner loop.
"""
            },
            {
                "heading": "6. Labeled continue",
                "body": """
A labeled continue skips to the next iteration of a specified enclosing labeled loop.

Example:

```java
outer:
for (int i = 1; i <= 3; i++) {

    for (int j = 1; j <= 2; j++) {

        if (j == 2) {
            continue outer;
        }

        System.out.println(i + " " + j);
    }
}
```

Output:

```text
1 1
2 1
3 1
```

When j becomes 2, execution continues with the next iteration of the outer loop.
"""
            },
            {
                "heading": "7. Difference Between break and continue",
                "body": """
| break | continue |
|---|---|
| Terminates the nearest enclosing loop or switch | Skips the current loop iteration |
| Control moves after the terminated construct | Control moves to the next loop iteration |
| Used to exit early | Used to skip selected iterations |

In a nested loop, an unlabeled break or continue affects only the nearest enclosing loop.
"""
            },
            {
                "heading": "8. Jump Statement Output Questions",
                "body": """
**Example 1:**

```java
for (int i = 1; i <= 5; i++) {
    if (i == 4) {
        break;
    }
    System.out.print(i + " ");
}
```

Output: `1 2 3`

**Example 2:**

```java
for (int i = 1; i <= 5; i++) {
    if (i % 2 == 0) {
        continue;
    }
    System.out.print(i + " ");
}
```

Output: `1 3 5`

**Example 3:**

```java
static int test() {
    return 10;
}
```

The method returns the integer value 10.
"""
            },
            {
                "heading": "9. Important Rules",
                "body": """
1. `break` can be used in loops and switch statements.
2. `continue` is used in loops, not as a switch statement exit.
3. `return` exits the current method.
4. A value-returning method must return a compatible value on every applicable normal completion path.
5. A void method can use `return;` without a value.
6. Labeled break and continue can target enclosing labeled statements and loops as permitted by Java's rules.
7. An unlabeled break affects only the nearest enclosing loop or switch.
8. An unlabeled continue affects only the nearest enclosing loop.
"""
            }
        ],
        "code": """public class Main {
    public static void main(String[] args) {

        System.out.println("Break:");

        for (int i = 1; i <= 5; i++) {
            if (i == 4) {
                break;
            }
            System.out.print(i + " ");
        }

        System.out.println();

        System.out.println("Continue:");

        for (int i = 1; i <= 5; i++) {
            if (i == 3) {
                continue;
            }
            System.out.print(i + " ");
        }

        System.out.println();

        System.out.println("Return example:");
        System.out.println(add(10, 20));
    }

    static int add(int a, int b) {
        return a + b;
    }
}""",
        "output": """Break:
1 2 3
Continue:
1 2 4 5
Return example:
30""",
        "diagram": """digraph JumpStatements {
    rankdir=TB;
    node [shape=box, style="rounded,filled", fillcolor="#E8F0FE"];
    A [label="Jump Statements"];
    B [label="break"];
    C [label="continue"];
    D [label="return"];
    E [label="Exit loop or switch"];
    F [label="Next loop iteration"];
    G [label="Exit current method"];
    A -> B;
    A -> C;
    A -> D;
    B -> E;
    C -> F;
    D -> G;
}""",
        "related": [
            ("Loops in Java", "loops"),
            ("Decision Making Statements", "decision"),
            ("First Java Program", "first_program")
        ],
        "exam_points": [
            "break terminates the nearest enclosing loop or switch.",
            "continue skips the current iteration.",
            "return exits the current method.",
            "A labeled break can exit an outer loop.",
            "A labeled continue proceeds to the next iteration of an outer loop.",
            "Unlabeled break and continue affect the nearest enclosing loop.",
            "A return statement may return a value or no value in a void method."
        ]
    }
}
