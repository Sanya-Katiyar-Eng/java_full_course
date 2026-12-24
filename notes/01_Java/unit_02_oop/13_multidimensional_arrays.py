
NOTES = {
    "multidimensional_array": {
        "title": "Multidimensional Arrays in Java",
        "unit": "Unit II — Object-Oriented Programming",
        "sections": [
            {
                "heading": "1. What is a Multidimensional Array?",
                "body": """
A multidimensional array is an array whose elements are themselves arrays.

Java supports arrays with two or more dimensions.

Examples:

- Two-dimensional array: `int[][]`
- Three-dimensional array: `int[][][]`
- Four-dimensional array: `int[][][][]`

A multidimensional array is technically an array of arrays, not a single continuous rectangular block by definition.
"""
            },
            {
                "heading": "2. Declaration",
                "body": """
Three-dimensional array declaration:

```java
int[][][] arr;
```

Four-dimensional array declaration:

```java
int[][][][] data;
```

The number of pairs of square brackets indicates the number of array dimensions in the declared type.
"""
            },
            {
                "heading": "3. Creation of a 3D Array",
                "body": """
Example:

```java
int[][][] arr = new int[2][3][4];
```

This creates:

- 2 outer elements.
- Each outer element refers to an array of 3 rows.
- Each row contains 4 integer elements.

Total number of integer elements:

```text
2 × 3 × 4 = 24
```

Each integer element initially contains zero.
"""
            },
            {
                "heading": "4. Initialization of a 3D Array",
                "body": """
A 3D array can be initialized directly:

```java
int[][][] arr = {
    {
        {1, 2},
        {3, 4}
    },
    {
        {5, 6},
        {7, 8}
    }
};
```

It contains two 2D arrays, each with two rows and two columns.
"""
            },
            {
                "heading": "5. Accessing Elements",
                "body": """
A 3D array uses three indexes.

Syntax:

```java
arr[i][j][k]
```

- i selects the outer array.
- j selects an inner row.
- k selects an element within that row.

Example:

```java
System.out.println(arr[1][0][1]);
```

All indexes must be within their corresponding array lengths.
"""
            },
            {
                "heading": "6. Traversing a 3D Array",
                "body": """
Three nested loops are commonly used.

```java
for (int i = 0; i < arr.length; i++) {
    for (int j = 0; j < arr[i].length; j++) {
        for (int k = 0; k < arr[i][j].length; k++) {
            System.out.print(arr[i][j][k] + " ");
        }
        System.out.println();
    }
}
```

The loop bounds use the actual length of each nested array, which also works for irregular structures.
"""
            },
            {
                "heading": "7. Understanding 3D Array Structure",
                "body": """
Consider:

```java
int[][][] arr = new int[2][2][3];
```

Conceptual structure:

```text
Outer array
 |
 +-- arr[0]
 |    +-- Row 0: 0 0 0
 |    +-- Row 1: 0 0 0
 |
 +-- arr[1]
      +-- Row 0: 0 0 0
      +-- Row 1: 0 0 0
```

Each nested array is a separate array object.
"""
            },
            {
                "heading": "8. Sum of All Elements in a 3D Array",
                "body": """
To calculate the sum, visit every element.

```java
int sum = 0;

for (int i = 0; i < arr.length; i++) {
    for (int j = 0; j < arr[i].length; j++) {
        for (int k = 0; k < arr[i][j].length; k++) {
            sum += arr[i][j][k];
        }
    }
}
```

For a rectangular 3D array with dimensions a × b × c, time complexity is O(a × b × c).
"""
            },
            {
                "heading": "9. Partially Created Multidimensional Arrays",
                "body": """
Java allows creation of an outer array without immediately creating all inner arrays.

Example:

```java
int[][][] arr = new int[2][][];
```

At this stage, the two elements of the outer array are null references.

Inner arrays can be created separately:

```java
arr[0] = new int[2][3];
arr[1] = new int[1][4];
```

This makes it possible to create irregular multidimensional arrays.
"""
            },
            {
                "heading": "10. Dimensions and Length Properties",
                "body": """
For:

```java
int[][][] arr = new int[2][3][4];
```

- `arr.length` = 2.
- `arr[0].length` = 3.
- `arr[0][0].length` = 4.

These lengths describe the arrays at each level.

If rows are irregular, different nested arrays can have different lengths.
"""
            },
            {
                "heading": "11. Applications of Multidimensional Arrays",
                "body": """
Multidimensional arrays are useful for representing:

- Scientific and mathematical data.
- Image pixel data.
- Game boards and 3D grids.
- Multiple matrices.
- Tables and datasets.
- Coordinates and simulation data.

For larger or dynamically changing data, collections or specialized data structures may be more suitable.
"""
            },
            {
                "heading": "12. Multidimensional Arrays vs Jagged Arrays",
                "body": """
A jagged array is a multidimensional array in which nested arrays have different lengths.

A rectangular 3D array has equal lengths at each corresponding level.

Example of a regular structure:

```java
int[][] arr = new int[2][3];
```

Example of an irregular structure:

```java
int[][] arr = {
    {1, 2, 3},
    {4, 5},
    {6}
};
```

Java supports both structures because arrays are arrays of references at nested levels.
"""
            },
            {
                "heading": "13. Common Errors",
                "body": """
- Accessing an inner array before creating it.
- Using an invalid index at any dimension.
- Assuming all nested arrays have the same length.
- Using the wrong number of indexes.
- Confusing the outer array length with inner array length.

Example:

```java
int[][][] arr = new int[2][][];
// arr[0][0][0] = 10; // NullPointerException
```

The inner arrays must first be initialized.
"""
            },
            {
                "heading": "14. Time Complexity",
                "body": """
For a rectangular 3D array with dimensions a × b × c:

| Operation | Time complexity |
|---|---|
| Access one element | O(1) |
| Traverse all elements | O(a × b × c) |
| Sum all elements | O(a × b × c) |
| Copy all elements | O(a × b × c) |

For irregular arrays, the total traversal cost is proportional to the total number of elements.
"""
            },
            {
                "heading": "15. Important Programming Questions",
                "body": """
Practice these programs:

1. Declare and initialize a 3D array.
2. Display all elements.
3. Find the sum of all elements.
4. Find maximum and minimum values.
5. Search for a value.
6. Count even and odd values.
7. Calculate the sum of each 2D layer.
8. Create an irregular 3D array.
9. Copy a multidimensional array.
10. Compare multidimensional arrays using deepEquals().
"""
            }
        ],
        "code": """public class Main {
    public static void main(String[] args) {
        int[][][] arr = {
            {
                {1, 2, 3},
                {4, 5, 6}
            },
            {
                {7, 8, 9},
                {10, 11, 12}
            }
        };

        int sum = 0;

        for (int i = 0; i < arr.length; i++) {
            System.out.println("Layer " + i + ":");

            for (int j = 0; j < arr[i].length; j++) {
                for (int k = 0; k < arr[i][j].length; k++) {
                    System.out.print(arr[i][j][k] + " ");
                    sum += arr[i][j][k];
                }
                System.out.println();
            }
        }

        System.out.println("Total Sum: " + sum);
        System.out.println("Outer Length: " + arr.length);
        System.out.println("Rows in Layer 0: " + arr[0].length);
        System.out.println("Columns in First Row: " + arr[0][0].length);
    }
}""",
        "output": """Layer 0:
1 2 3
4 5 6
Layer 1:
7 8 9
10 11 12
Total Sum: 78
Outer Length: 2
Rows in Layer 0: 2
Columns in First Row: 3""",
        "diagram": """digraph ThreeDArray {
    graph [rankdir=TB, bgcolor="transparent"];
    node [shape=box, style="rounded,filled", fillcolor="#263449", fontcolor="white", color="#7C9CCB"];
    edge [color="#9CA3AF"];

    A [label="3D Array"];
    B [label="Layer 0"];
    C [label="Layer 1"];
    D [label="2D Array"];
    E [label="Rows and Columns"];

    A -> B;
    A -> C;
    B -> D;
    C -> D;
    D -> E;
}""",
        "related": [
            ("Introduction to Arrays", "arrays_intro"),
            ("One-Dimensional Arrays", "one_dimensional_array"),
            ("Two-Dimensional Arrays", "two_dimensional_array"),
            ("Jagged Arrays", "jagged_arrays"),
            ("Array of Objects", "array_of_objects")
        ],
        "exam_points": [
            "A multidimensional array is an array of arrays.",
            "A 3D array uses three indexes.",
            "The outer array length gives the number of outer elements.",
            "Each nested array has its own length.",
            "Java supports partially created multidimensional arrays.",
            "Nested arrays can have different lengths.",
            "Accessing an uninitialized inner array can cause NullPointerException.",
            "Accessing an invalid index causes ArrayIndexOutOfBoundsException.",
            "Traversal uses nested loops.",
            "Traversal cost is proportional to the total number of elements."
        ]
    }
}
