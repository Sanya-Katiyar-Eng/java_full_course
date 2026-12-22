
NOTES = {
    "loops": {
        "title": "Loops in Java",
        "unit": "Unit I — Java Fundamentals",
        "sections": [
            {
                "heading": "1. Introduction to Loops",
                "body": """
A loop is a control structure that repeatedly executes a block of code while a condition is satisfied or for a specified number of iterations.

Loops reduce code repetition.

Java provides:

1. for loop
2. while loop
3. do-while loop
4. Enhanced for loop (for-each)

The main loop components are initialization, condition, body and update.
"""
            },
            {
                "heading": "2. for Loop",
                "body": """
A for loop is commonly used when the number of iterations is known or controlled by a counter.

Syntax:

```java
for (initialization; condition; update) {
    // statements
}
```

Example:

```java
for (int i = 1; i <= 5; i++) {
    System.out.println(i);
}
```

Output:

```text
1
2
3
4
5
```

Execution order:
1. Initialization executes once.
2. Condition is checked.
3. If true, loop body executes.
4. Update executes.
5. Condition is checked again.

When the condition becomes false, the loop terminates.
"""
            },
            {
                "heading": "3. while Loop",
                "body": """
A while loop checks the condition before executing the body.

Syntax:

```java
while (condition) {
    // statements
}
```

Example:

```java
int i = 1;

while (i <= 5) {
    System.out.println(i);
    i++;
}
```

Output:

```text
1
2
3
4
5
```

A while loop may execute zero times if its initial condition is false.
"""
            },
            {
                "heading": "4. do-while Loop",
                "body": """
A do-while loop checks its condition after executing the body.

Syntax:

```java
do {
    // statements
} while (condition);
```

Example:

```java
int i = 1;

do {
    System.out.println(i);
    i++;
} while (i <= 5);
```

Output:

```text
1
2
3
4
5
```

Important: A do-while loop executes at least once, even if the condition is initially false.

The semicolon after the while condition is required.
"""
            },
            {
                "heading": "5. Enhanced for Loop (for-each)",
                "body": """
The enhanced for loop is used to traverse arrays and iterable collections.

Syntax:

```java
for (dataType variable : arrayOrCollection) {
    // statements
}
```

Example:

```java
int[] numbers = {10, 20, 30};

for (int number : numbers) {
    System.out.println(number);
}
```

Output:

```text
10
20
30
```

Advantages:
- Simple syntax.
- Useful for traversing all elements.
- No need to manage an index manually.

Limitations:
- Does not directly provide the current index.
- Not suitable when you need to control the index or skip elements by changing the traversal position.
"""
            },
            {
                "heading": "6. Nested Loops",
                "body": """
A loop placed inside another loop is called a nested loop.

Example:

```java
for (int i = 1; i <= 3; i++) {
    for (int j = 1; j <= 2; j++) {
        System.out.println(i + " " + j);
    }
}
```

Output:

```text
1 1
1 2
2 1
2 2
3 1
3 2
```

For each iteration of the outer loop, the inner loop completes all its iterations.

If the outer loop executes m times and the inner loop executes n times per outer iteration, the inner body executes m × n times.
"""
            },
            {
                "heading": "7. Infinite Loops",
                "body": """
An infinite loop continues executing because its termination condition never becomes false.

Example:

```java
while (true) {
    System.out.println("Running");
}
```

Another example:

```java
for (;;) {
    System.out.println("Running");
}
```

An infinite loop may be intentional, such as in server applications, but it should have a suitable termination mechanism when required.
"""
            },
            {
                "heading": "8. Loop Comparison",
                "body": """
| Feature | for | while | do-while |
|---|---|---|---|
| Condition checked | Before body | Before body | After body |
| Minimum executions | 0 | 0 | 1 |
| Initialization location | Header | Usually before loop | Usually before loop |
| Common use | Counter-based repetition | Condition-based repetition | At least one execution required |

The enhanced for loop is primarily used for traversing arrays and iterable collections.
"""
            },
            {
                "heading": "9. Loop Numericals and Dry Run",
                "body": """
**Example 1:**

```java
int sum = 0;

for (int i = 1; i <= 5; i++) {
    sum += i;
}

System.out.println(sum);
```

Calculation:

1 + 2 + 3 + 4 + 5 = 15

Output: `15`

**Example 2:**

```java
int i = 5;

while (i > 0) {
    System.out.print(i + " ");
    i -= 2;
}
```

Output:

```text
5 3 1
```

**Example 3:**

```java
int i = 10;

do {
    System.out.println(i);
} while (i < 5);
```

Output:

```text
10
```

The body executes once before the condition is checked.
"""
            },
            {
                "heading": "10. Common Loop Errors",
                "body": """
1. Forgetting the update expression.
2. Using the wrong comparison condition.
3. Creating an accidental infinite loop.
4. Using `<=` instead of `<` and causing an extra iteration.
5. Accessing an array index outside its valid range.
6. Placing a semicolon immediately after a loop header unintentionally.
7. Confusing the number of iterations with the final counter value.
"""
            }
        ],
        "code": """public class Main {
    public static void main(String[] args) {

        System.out.println("For loop:");

        for (int i = 1; i <= 3; i++) {
            System.out.println(i);
        }

        System.out.println("While loop:");

        int j = 1;
        while (j <= 3) {
            System.out.println(j);
            j++;
        }

        System.out.println("Do-while loop:");

        int k = 1;
        do {
            System.out.println(k);
            k++;
        } while (k <= 3);

        System.out.println("Enhanced for loop:");

        int[] numbers = {10, 20, 30};

        for (int number : numbers) {
            System.out.println(number);
        }
    }
}""",
        "output": """For loop:
1
2
3
While loop:
1
2
3
Do-while loop:
1
2
3
Enhanced for loop:
10
20
30""",
        "diagram": """digraph Loops {
    rankdir=TB;
    node [shape=box, style="rounded,filled", fillcolor="#E8F0FE"];
    A [label="Start"];
    B [label="Check Condition"];
    C [label="Condition True?"];
    D [label="Execute Loop Body"];
    E [label="Update"];
    F [label="Exit Loop"];
    A -> B -> C;
    C -> D [label="Yes"];
    D -> E -> B;
    C -> F [label="No"];
}""",
        "related": [
            ("Decision Making Statements", "decision"),
            ("Operators and Precedence", "operators"),
            ("Jump Statements", "jump"),
            ("Variables", "variables")
        ],
        "exam_points": [
            "for, while and do-while are Java loops.",
            "while checks the condition before executing its body.",
            "do-while executes its body at least once.",
            "The do-while statement ends with a semicolon.",
            "Enhanced for is used to traverse arrays and iterable collections.",
            "A nested loop contains another loop.",
            "A missing update can cause an infinite loop.",
            "A loop can execute zero times if its initial condition is false, except do-while.",
            "For nested loops, iteration counts multiply when the inner count is fixed."
        ]
    }
}
