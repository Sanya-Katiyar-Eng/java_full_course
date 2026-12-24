
NOTES = {
    "arrays_intro": {
        "title": "Introduction to Arrays in Java",
        "unit": "Unit II — Object-Oriented Programming",
        "sections": [
            {
                "heading": "1. What is an Array?",
                "body": """
An **array** is a data structure that stores a fixed number of values of the same component type under one variable name.

Each element is accessed using an integer index.

Example:

```java
int[] marks = {80, 75, 90, 85, 95};
```

Instead of declaring five separate variables, we can store all five marks in one array.

Important characteristics:

- Array size is fixed after creation.
- Indexing starts from 0.
- Array elements are accessed using indexes.
- Arrays can store primitive values or object references.
- Arrays are objects in Java.
"""
            },
            {
                "heading": "2. Why are Arrays Required?",
                "body": """
Suppose we need to store marks of 100 students.

Without an array, we might need 100 separate variables.

With an array:

```java
int[] marks = new int[100];
```

Advantages:

- Stores multiple related values.
- Reduces the number of variables.
- Supports easy traversal using loops.
- Provides direct indexed access.
- Useful for searching, sorting and mathematical operations.

Limitation: The size cannot be changed after an array is created.
"""
            },
            {
                "heading": "3. Array Declaration",
                "body": """
An array variable can be declared using either of these forms:

```java
int[] numbers;
```

or

```java
int numbers[];
```

The first form is generally preferred because the brackets clearly belong to the array type.

Other examples:

```java
double[] prices;
char[] letters;
String[] names;
boolean[] results;
```

Declaration creates an array reference variable. It does not yet create the array object.
"""
            },
            {
                "heading": "4. Array Creation",
                "body": """
An array object can be created using the `new` keyword.

Syntax:

```java
dataType[] arrayName = new dataType[size];
```

Example:

```java
int[] numbers = new int[5];
```

This creates an integer array containing five elements.

The indexes are:

```text
0  1  2  3  4
```

The array length is fixed at 5.
"""
            },
            {
                "heading": "5. Declaration, Creation and Initialization",
                "body": """
These are three related but different operations.

**Declaration:**

```java
int[] arr;
```

**Creation:**

```java
arr = new int[5];
```

**Initialization:**

```java
arr[0] = 10;
arr[1] = 20;
```

They can also be combined:

```java
int[] arr = {10, 20, 30, 40};
```

An array initializer can be used directly with a declaration, or with an explicitly typed array creation expression.
"""
            },
            {
                "heading": "6. Default Values of Array Elements",
                "body": """
When an array is created, its elements receive default values.

| Data type | Default value |
|---|---|
| byte | 0 |
| short | 0 |
| int | 0 |
| long | 0L |
| float | 0.0f |
| double | 0.0 |
| char | '\\u0000' |
| boolean | false |
| Object references | null |

Example:

```java
int[] numbers = new int[3];
System.out.println(numbers[0]);
```

Output:

```text
0
```

Array elements are initialized automatically; local variables are not automatically initialized in the same way.
"""
            },
            {
                "heading": "7. Array Indexing",
                "body": """
Array indexing starts from zero.

For an array of length n, valid indexes are:

```text
0 to n - 1
```

Example:

```java
int[] arr = {10, 20, 30, 40};

System.out.println(arr[0]); // 10
System.out.println(arr[2]); // 30
```

Trying to access an invalid index causes `ArrayIndexOutOfBoundsException` at runtime.

```java
// arr[4] is invalid because valid indexes are 0 to 3.
```
"""
            },
            {
                "heading": "8. The length Property",
                "body": """
Java arrays have a public final field named `length`.

Example:

```java
int[] arr = {10, 20, 30};

System.out.println(arr.length);
```

Output:

```text
3
```

Important distinction:

- Array: `arr.length`
- String: `str.length()`
- Collection such as ArrayList: `list.size()`

Array length is not a method.
"""
            },
            {
                "heading": "9. Types of Arrays",
                "body": """
Common classifications:

1. One-dimensional array.
2. Two-dimensional array.
3. Multidimensional array.
4. Jagged array.
5. Array of objects.

A two-dimensional array in Java is actually an array whose elements are references to other arrays. This means its rows can have different lengths.
"""
            },
            {
                "heading": "10. Array Memory Representation",
                "body": """
An array is an object in Java.

The array object contains its length and indexed component values.

For an array of primitive type, the component values are primitive values.

For an array of reference type, the component values are references to objects, or null.

Conceptual example:

```java
int[] arr = {10, 20, 30};
```

```text
arr
 |
 v
+----+----+----+
| 10 | 20 | 30 |
+----+----+----+
  0    1    2
```

The exact physical memory layout is JVM implementation-dependent.
"""
            },
            {
                "heading": "11. Array Traversal",
                "body": """
Traversal means visiting each element of an array.

**Using a for loop:**

```java
int[] arr = {10, 20, 30};

for (int i = 0; i < arr.length; i++) {
    System.out.println(arr[i]);
}
```

**Using an enhanced for loop:**

```java
for (int value : arr) {
    System.out.println(value);
}
```

Use an indexed loop when you need the index or need to update elements by position.
"""
            },
            {
                "heading": "12. Arrays and Objects",
                "body": """
Arrays are objects in Java and are created dynamically.

Example:

```java
int[] arr = new int[5];

System.out.println(arr instanceof Object);
```

Output:

```text
true
```

Array variables hold references to array objects.

Assigning one array variable to another copies the reference, not all array elements.

```java
int[] a = {10, 20};
int[] b = a;

b[0] = 99;

System.out.println(a[0]); // 99
```
"""
            },
            {
                "heading": "13. Copying an Array",
                "body": """
Assigning one array variable to another does not create an independent copy.

**Reference copy:**

```java
int[] a = {1, 2, 3};
int[] b = a;
```

Both variables refer to the same array.

**Copy using Arrays.copyOf():**

```java
import java.util.Arrays;

int[] a = {1, 2, 3};
int[] b = Arrays.copyOf(a, a.length);
```

Now b is a separate array containing copied values.

For arrays of object references, this is a shallow copy: the references are copied, not the referenced objects themselves.
"""
            },
            {
                "heading": "14. Arrays Utility Class",
                "body": """
The `java.util.Arrays` class provides useful static methods for working with arrays.

Important methods:

| Method | Purpose |
|---|---|
| `Arrays.toString(arr)` | Converts elements into readable text |
| `Arrays.sort(arr)` | Sorts an array |
| `Arrays.binarySearch(arr, key)` | Searches a sorted array |
| `Arrays.equals(a, b)` | Compares corresponding elements |
| `Arrays.fill(arr, value)` | Fills the array |
| `Arrays.copyOf(arr, n)` | Copies an array |
| `Arrays.copyOfRange(arr, from, to)` | Copies a specified range |
| `Arrays.deepToString(arr)` | Displays nested array contents |
| `Arrays.deepEquals(a, b)` | Compares nested arrays |

Most of these methods are overloaded for different array types.
"""
            },
            {
                "heading": "15. Array Advantages and Limitations",
                "body": """
**Advantages:**

- Direct indexed access.
- Easy traversal.
- Stores multiple values of one component type.
- Useful for implementing other data structures.
- Low conceptual overhead.

**Limitations:**

- Fixed length.
- Insertion and deletion may require shifting.
- Resizing requires a new array.
- Arrays do not provide all the dynamic operations of collection classes.
"""
            },
            {
                "heading": "16. Time Complexity of Basic Array Operations",
                "body": """
| Operation | Typical time complexity |
|---|---|
| Access by index | O(1) |
| Update by index | O(1) |
| Linear search | O(n) |
| Traversal | O(n) |
| Copy all elements | O(n) |
| Insert at beginning | O(n) |
| Delete from beginning | O(n) |

Insertion and deletion at arbitrary positions generally require shifting elements.

The complexity assumes ordinary fixed-size array operations and excludes allocation-specific details.
"""
            },
            {
                "heading": "17. Common Array Errors",
                "body": """
**1. Invalid index**

```java
int[] arr = new int[3];
// arr[3] = 10; // Invalid
```

**2. Using length() on an array**

```java
// arr.length() // Incorrect
arr.length;     // Correct
```

**3. Using an array without creating it**

```java
int[] arr;
// arr[0] = 10; // Not initialized
```

**4. Confusing reference copying with array copying**

```java
int[] b = a;
```

This copies the reference, not the complete array.
"""
            }
        ],
        "code": """import java.util.Arrays;

public class Main {
    public static void main(String[] args) {
        int[] marks = {80, 75, 90, 85, 95};

        System.out.println("Array Elements:");

        for (int i = 0; i < marks.length; i++) {
            System.out.println("Index " + i + ": " + marks[i]);
        }

        System.out.println("Length: " + marks.length);

        int total = 0;

        for (int mark : marks) {
            total += mark;
        }

        System.out.println("Total: " + total);
        System.out.println("Average: " + (double) total / marks.length);

        int[] copied = Arrays.copyOf(marks, marks.length);
        System.out.println("Copied Array: " + Arrays.toString(copied));
    }
}""",
        "output": """Array Elements:
Index 0: 80
Index 1: 75
Index 2: 90
Index 3: 85
Index 4: 95
Length: 5
Total: 425
Average: 85.0
Copied Array: [80, 75, 90, 85, 95]""",
        "diagram": """digraph ArrayIntro {
    graph [rankdir=TB, bgcolor="transparent"];
    node [shape=record, style="filled", fillcolor="#263449", fontcolor="white", color="#7C9CCB"];

    A [label="{Array: marks|{Index 0|80}|{Index 1|75}|{Index 2|90}|{Index 3|85}|{Index 4|95}}"];
}""",
        "related": [
            ("One-Dimensional Arrays", "one_dimensional_array"),
            ("Two-Dimensional Arrays", "two_dimensional_array"),
            ("Multidimensional Arrays", "multidimensional_array"),
            ("Array Operations and Utility Methods", "array_operations"),
            ("Classes in Java", "classes")
        ],
        "exam_points": [
            "Array indexes start from zero.",
            "Array length is fixed after creation.",
            "Arrays are objects in Java.",
            "Array elements receive default values.",
            "The last valid index is length - 1.",
            "Array length is accessed using the length field.",
            "Access by index takes O(1) time.",
            "Linear search takes O(n) time.",
            "Assigning one array reference to another does not copy the elements.",
            "Arrays.copyOf() creates a new array.",
            "Arrays.sort() sorts array elements.",
            "Arrays.binarySearch() expects sorted input for meaningful search results.",
            "ArrayIndexOutOfBoundsException occurs for an invalid index."
        ]
    }
}
