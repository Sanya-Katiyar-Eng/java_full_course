
NOTES = {
    "operators": {
        "title": "Operators and Precedence",
        "unit": "Unit I — Java Fundamentals",
        "sections": [
            {
                "heading": "1. Introduction to Operators",
                "body": """
An operator is a symbol that performs an operation on one or more operands.

Example:

```java
int result = 10 + 5;
```

Here:
- `10` and `5` are operands.
- `+` is the operator.
- `15` is the result.

Operators are classified according to the operation they perform.
"""
            },
            {
                "heading": "2. Arithmetic Operators",
                "body": """
Arithmetic operators perform mathematical calculations.

| Operator | Meaning | Example |
|---|---|---|
| + | Addition | 10 + 5 = 15 |
| - | Subtraction | 10 - 5 = 5 |
| * | Multiplication | 10 * 5 = 50 |
| / | Division | 10 / 5 = 2 |
| % | Remainder | 10 % 3 = 1 |

**Important: Integer division**

```java
System.out.println(10 / 3);
System.out.println(10.0 / 3);
```

Output:

```text
3
3.3333333333333335
```

When both operands are integers, the fractional part is discarded.

**Modulo operator:**

```java
System.out.println(17 % 5);
```

Output: `2`

For integer operands, division by zero causes `ArithmeticException`.
"""
            },
            {
                "heading": "3. Unary Operators",
                "body": """
Unary operators operate on a single operand.

| Operator | Meaning |
|---|---|
| + | Unary plus |
| - | Unary minus |
| ++ | Increment |
| -- | Decrement |
| ! | Logical NOT |
| ~ | Bitwise complement |

**Pre-increment:**

```java
int a = 5;
int b = ++a;

System.out.println(a);
System.out.println(b);
```

Output:

```text
6
6
```

**Post-increment:**

```java
int a = 5;
int b = a++;

System.out.println(a);
System.out.println(b);
```

Output:

```text
6
5
```

Pre-increment changes the value before its value is used in the expression. Post-increment uses the old value first, then increments.
"""
            },
            {
                "heading": "4. Relational Operators",
                "body": """
Relational operators compare two values and produce a boolean result.

| Operator | Meaning |
|---|---|
| == | Equal to |
| != | Not equal to |
| > | Greater than |
| < | Less than |
| >= | Greater than or equal to |
| <= | Less than or equal to |

Example:

```java
int a = 10;
int b = 20;

System.out.println(a < b);
System.out.println(a == b);
```

Output:

```text
true
false
```

Note: `==` compares primitive values. For objects, it compares reference identity, not necessarily the content. Use appropriate methods such as `equals()` when comparing object content.
"""
            },
            {
                "heading": "5. Logical Operators",
                "body": """
Logical operators combine or reverse boolean expressions.

| Operator | Meaning |
|---|---|
| && | Logical AND |
| || | Logical OR |
| ! | Logical NOT |

Truth table:

| A | B | A && B | A || B |
|---|---|---|---|
| false | false | false | false |
| false | true | false | true |
| true | false | false | true |
| true | true | true | true |

**Short-circuit evaluation**

For `&&`, if the first condition is false, the second condition is not evaluated.

For `||`, if the first condition is true, the second condition is not evaluated.

Example:

```java
int a = 10;

if (a > 5 && a < 20) {
    System.out.println("Valid");
}
```

Output: `Valid`

The operators `&&` and `||` use short-circuit evaluation. `&` and `|` can also operate on boolean operands but evaluate both operands.
"""
            },
            {
                "heading": "6. Bitwise Operators",
                "body": """
Bitwise operators work on individual bits of integral values.

| Operator | Meaning |
|---|---|
| & | Bitwise AND |
| \\| | Bitwise OR |
| ^ | Bitwise XOR |
| ~ | Bitwise complement |

Example:

```java
int a = 5;  // 0101
int b = 3;  // 0011

System.out.println(a & b);
System.out.println(a | b);
System.out.println(a ^ b);
```

Output:

```text
1
7
6
```

Bitwise truth table:

| A | B | AND | OR | XOR |
|---|---|---|---|---|
| 0 | 0 | 0 | 0 | 0 |
| 0 | 1 | 0 | 1 | 1 |
| 1 | 0 | 0 | 1 | 1 |
| 1 | 1 | 1 | 1 | 0 |

`~` flips all bits of an integer value.

Example:

```java
System.out.println(~5);
```

Output: `-6`

Java uses two's-complement representation for signed integer values.
"""
            },
            {
                "heading": "7. Shift Operators",
                "body": """
Shift operators move the bits of an integer value.

| Operator | Meaning |
|---|---|
| << | Left shift |
| >> | Signed right shift |
| >>> | Unsigned right shift |

**Left shift:**

```java
System.out.println(5 << 1);
```

Output: `10`

For suitable values, shifting left by one position multiplies the value by two.

**Signed right shift:**

```java
System.out.println(8 >> 1);
```

Output: `4`

**Unsigned right shift:**

```java
System.out.println(-8 >>> 1);
```

The result is a large positive integer because zero bits are shifted into the left side.

Important:
- `>>` preserves the sign bit.
- `>>>` fills the leftmost positions with zero.
- Shift distance is masked by Java according to the width of the left operand: 5 bits for `int`, 6 bits for `long`.
"""
            },
            {
                "heading": "8. Assignment Operators",
                "body": """
Assignment operators assign values to variables.

| Operator | Example | Equivalent form |
|---|---|---|
| = | a = 5 | Assign |
| += | a += 2 | a = a + 2 |
| -= | a -= 2 | a = a - 2 |
| *= | a *= 2 | a = a * 2 |
| /= | a /= 2 | a = a / 2 |
| %= | a %= 2 | a = a % 2 |
| &= | a &= 2 | a = a & 2 |
| |= | a |= 2 | a = a | 2 |
| ^= | a ^= 2 | a = a ^ 2 |
| <<= | a <<= 2 | a = a << 2 |
| >>= | a >>= 2 | a = a >> 2 |
| >>>= | a >>>= 2 | a = a >>> 2 |

Compound assignment includes an implicit conversion to the left-hand variable's type.
"""
            },
            {
                "heading": "9. Ternary Operator",
                "body": """
The ternary operator is a conditional operator that uses three operands.

Syntax:

```java
condition ? expression1 : expression2;
```

Example:

```java
int a = 10;
int b = 20;

int max = (a > b) ? a : b;

System.out.println(max);
```

Output:

```text
20
```

If the condition is true, the first expression is selected; otherwise, the second is selected.
"""
            },
            {
                "heading": "10. Operator Precedence and Associativity",
                "body": """
**Precedence** determines which operator is grouped first.

**Associativity** determines grouping when operators of the same precedence appear together.

Simplified precedence table, from higher to lower:

| Level | Operators | Associativity |
|---|---|---|
| 1 | postfix `expr++`, `expr--` | Left to right |
| 2 | unary `++`, `--`, `+`, `-`, `!`, `~` | Right to left |
| 3 | `*`, `/`, `%` | Left to right |
| 4 | `+`, `-` | Left to right |
| 5 | `<<`, `>>`, `>>>` | Left to right |
| 6 | `<`, `<=`, `>`, `>=`, `instanceof` | Left to right |
| 7 | `==`, `!=` | Left to right |
| 8 | `&` | Left to right |
| 9 | `^` | Left to right |
| 10 | `\\|` | Left to right |
| 11 | `&&` | Left to right |
| 12 | `\\|\\|` | Left to right |
| 13 | `?:` | Right to left |
| 14 | `=`, `+=`, `-=`, `*=`, `/=`, etc. | Right to left |

Parentheses can override the normal grouping.

Example:

```java
int result = 10 + 5 * 2;
System.out.println(result);
```

Output: `20`

Multiplication has higher precedence than addition.

```java
int result = (10 + 5) * 2;
System.out.println(result);
```

Output: `30`

**Associativity example:**

```java
int result = 20 / 5 * 2;
```

Division and multiplication have the same precedence and associate left to right.

Calculation: `(20 / 5) * 2 = 8`.
"""
            },
            {
                "heading": "11. Important Output-Based Examples",
                "body": """
**Example 1:**

```java
System.out.println(10 + 20 / 5);
```

Output: `14`

**Example 2:**

```java
System.out.println(10 - 3 * 2);
```

Output: `4`

**Example 3:**

```java
System.out.println(10 > 5 && 5 < 2);
```

Output: `false`

**Example 4:**

```java
int x = 5;
System.out.println(x++ + ++x);
```

Output: `12`

Explanation: First operand uses 5 and increments x to 6. Second operand increments x to 7 and uses 7. Total = 12.

**Example 5:**

```java
System.out.println(5 ^ 3);
```

Output: `6`

Binary: `0101 XOR 0011 = 0110`.
"""
            }
        ],
        "code": """public class Main {
    public static void main(String[] args) {

        int a = 10;
        int b = 3;

        System.out.println("Addition: " + (a + b));
        System.out.println("Division: " + (a / b));
        System.out.println("Remainder: " + (a % b));

        System.out.println("Greater: " + (a > b));
        System.out.println("Logical: " + (a > 5 && b < 5));

        System.out.println("Bitwise AND: " + (a & b));
        System.out.println("Left shift: " + (a << 1));

        int max = (a > b) ? a : b;
        System.out.println("Maximum: " + max);

        System.out.println("Precedence: " + (a + b * 2));
    }
}""",
        "output": """Addition: 13
Division: 3
Remainder: 1
Greater: true
Logical: true
Bitwise AND: 2
Left shift: 20
Maximum: 10
Precedence: 16""",
        "diagram": """digraph Operators {
    rankdir=TB;
    node [shape=box, style="rounded,filled", fillcolor="#E8F0FE"];
    A [label="Java Operators"];
    B [label="Arithmetic"];
    C [label="Unary"];
    D [label="Relational and Logical"];
    E [label="Bitwise and Shift"];
    F [label="Assignment"];
    G [label="Ternary"];
    A -> B;
    A -> C;
    A -> D;
    A -> E;
    A -> F;
    A -> G;
}""",
        "related": [
            ("Data Types", "data_types"),
            ("Variables", "variables"),
            ("Type Conversion", "type_conversion"),
            ("Decision Making Statements", "decision")
        ],
        "exam_points": [
            "Integer division discards the fractional part.",
            "The % operator returns the remainder.",
            "Pre-increment changes the value before expression use.",
            "Post-increment uses the old value before incrementing.",
            "Relational operators return boolean values.",
            "&& and || perform short-circuit evaluation.",
            "Bitwise operators work on integral values.",
            ">> is signed right shift; >>> is unsigned right shift.",
            "Multiplication has higher precedence than addition.",
            "Assignment operators associate from right to left.",
            "The ternary operator uses three operands.",
            "Parentheses can change expression grouping."
        ]
    }
}
