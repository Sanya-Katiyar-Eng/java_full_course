
NOTES = {
    "two_dimensional_array": {
        "title": "Two-Dimensional Arrays in Java",
        "unit": "Unit II — Object-Oriented Programming",
        "sections": [
            {
                "heading": "1. What is a Two-Dimensional Array?",
                "body": """
A two-dimensional array is an array of arrays, commonly used to represent rows and columns.

Example:

```java
int[][] matrix = {
    {10, 20, 30},
    {40, 50, 60},
    {70, 80, 90}
};
```

Conceptual representation:

```text
       Column
       0   1   2
Row 0 10  20  30
Row 1 40  50  60
Row 2 70  80  90
```

Each element is accessed using two indexes: row and column.
"""
            },
            {
                "heading": "2. Declaration of 2D Array",
                "body": """
Syntax:

```java
dataType[][] arrayName;
```

Example:

```java
int[][] matrix;
```

Alternative declaration:

```java
int matrix[][];
```

The first style is generally preferred.
"""
            },
            {
                "heading": "3. Creation of 2D Array",
                "body": """
A two-dimensional array can be created as follows:

```java
int[][] matrix = new int[3][4];
```

This creates an outer array containing three row references, and each row is a separate integer array of length four.

The total number of elements is:

```text
3 × 4 = 12
```

All integer elements initially contain zero.
"""
            },
            {
                "heading": "4. Initialization of 2D Array",
                "body": """
Direct initialization:

```java
int[][] matrix = {
    {1, 2, 3},
    {4, 5, 6},
    {7, 8, 9}
};
```

Using individual assignments:

```java
int[][] matrix = new int[2][2];

matrix[0][0] = 10;
matrix[0][1] = 20;
matrix[1][0] = 30;
matrix[1][1] = 40;
```
"""
            },
            {
                "heading": "5. Accessing 2D Array Elements",
                "body": """
Two indexes are used:

```java
matrix[row][column]
```

Example:

```java
int[][] matrix = {
    {10, 20},
    {30, 40}
};

System.out.println(matrix[1][0]);
```

Output:

```text
30
```

The first index identifies the row. The second identifies the column within that row.
"""
            },
            {
                "heading": "6. Traversing a 2D Array",
                "body": """
Nested loops are commonly used to traverse a matrix.

```java
int[][] matrix = {
    {1, 2, 3},
    {4, 5, 6}
};

for (int i = 0; i < matrix.length; i++) {
    for (int j = 0; j < matrix[i].length; j++) {
        System.out.print(matrix[i][j] + " ");
    }
    System.out.println();
}
```

Output:

```text
1 2 3
4 5 6
```

`matrix.length` gives the number of rows.

`matrix[i].length` gives the number of elements in row i.
"""
            },
            {
                "heading": "7. Row and Column Length",
                "body": """
For:

```java
int[][] matrix = new int[3][4];
```

- `matrix.length` is 3.
- `matrix[0].length` is 4.
- `matrix[1].length` is 4.
- `matrix[2].length` is 4.

The number of columns is not stored as a separate property of the outer array. Each row has its own length.
"""
            },
            {
                "heading": "8. Sum of All Matrix Elements",
                "body": """
To calculate the sum, visit every row and column.

```java
int[][] matrix = {
    {1, 2, 3},
    {4, 5, 6}
};

int sum = 0;

for (int i = 0; i < matrix.length; i++) {
    for (int j = 0; j < matrix[i].length; j++) {
        sum += matrix[i][j];
    }
}

System.out.println(sum);
```

Output:

```text
21
```

Time complexity: O(rows × columns).
"""
            },
            {
                "heading": "9. Row-Wise and Column-Wise Sum",
                "body": """
**Row-wise sum:**

Add every element of one row before moving to the next row.

**Column-wise sum:**

Add elements at the same column position across rows.

Example:

```text
1  2  3
4  5  6
```

Row sums:

```text
6
15
```

Column sums:

```text
5
7
9
```

For irregular rows, column-wise processing must check whether each row contains the requested column.
"""
            },
            {
                "heading": "10. Matrix Addition",
                "body": """
Two matrices can be added if they have the same number of rows and columns.

Formula:

```text
C[i][j] = A[i][j] + B[i][j]
```

Example:

```text
A:       B:       C:
1 2      5 6      6  8
3 4      7 8     10 12
```

Each corresponding element is added.
"""
            },
            {
                "heading": "11. Matrix Subtraction",
                "body": """
Matrix subtraction also requires equal dimensions.

Formula:

```text
C[i][j] = A[i][j] - B[i][j]
```

Example:

```text
A:       B:       C:
5 6      1 2      4 4
7 8      3 4      4 4
```
"""
            },
            {
                "heading": "12. Matrix Multiplication",
                "body": """
Matrix multiplication is possible when:

```text
Columns of A = Rows of B
```

If A has dimensions m × n and B has dimensions n × p, the result C has dimensions m × p.

Formula:

```text
C[i][j] = sum of A[i][k] * B[k][j]
```

Java implementation:

```java
for (int i = 0; i < rowsA; i++) {
    for (int j = 0; j < columnsB; j++) {
        for (int k = 0; k < columnsA; k++) {
            result[i][j] += A[i][k] * B[k][j];
        }
    }
}
```

For the standard algorithm, time complexity is O(m × n × p).
"""
            },
            {
                "heading": "13. Transpose of a Matrix",
                "body": """
The transpose is obtained by converting rows into columns and columns into rows.

If A has dimensions m × n, its transpose has dimensions n × m.

Formula:

```text
transpose[j][i] = A[i][j]
```

Example:

```text
Original:       Transpose:
1 2 3           1 4
4 5 6           2 5
                3 6
```

A rectangular matrix needs a separate result array with reversed dimensions.
"""
            },
            {
                "heading": "14. Diagonal Elements",
                "body": """
For a square matrix:

- Main diagonal elements have row index equal to column index.
- Secondary diagonal elements satisfy row + column = n - 1.

Example:

```text
1 2 3
4 5 6
7 8 9
```

Main diagonal:

```text
1, 5, 9
```

Secondary diagonal:

```text
3, 5, 7
```

The matrix must be square for both complete diagonals to have this standard interpretation.
"""
            },
            {
                "heading": "15. Upper and Lower Triangular Matrices",
                "body": """
A square matrix is upper triangular when all elements below its main diagonal are zero.

A square matrix is lower triangular when all elements above its main diagonal are zero.

Upper triangular example:

```text
1 2 3
0 4 5
0 0 6
```

Lower triangular example:

```text
1 0 0
2 3 0
4 5 6
```
"""
            },
            {
                "heading": "16. Symmetric Matrix",
                "body": """
A square matrix is symmetric when it is equal to its transpose.

Mathematical condition:

```text
A[i][j] = A[j][i]
```

Example:

```text
1 2 3
2 4 5
3 5 6
```

The values mirrored across the main diagonal are equal.
"""
            },
            {
                "heading": "17. Jagged Arrays and 2D Arrays",
                "body": """
Java's two-dimensional arrays can have rows of different lengths.

Example:

```java
int[][] arr = {
    {1, 2, 3},
    {4, 5},
    {6}
};
```

This is a jagged array.

Each row must be traversed using its own length:

```java
for (int i = 0; i < arr.length; i++) {
    for (int j = 0; j < arr[i].length; j++) {
        System.out.print(arr[i][j] + " ");
    }
    System.out.println();
}
```

The dedicated Jagged Arrays chapter covers this concept in more detail.
"""
            },
            {
                "heading": "18. Common 2D Array Errors",
                "body": """
- Using the column count as matrix.length.
- Accessing an invalid row or column.
- Assuming all rows have equal length.
- Multiplying matrices with incompatible dimensions.
- Adding matrices with different dimensions.
- Using the original dimensions for a transpose result.
- Forgetting to initialize inner row arrays when creating an outer array only.

Example:

```java
int[][] matrix = new int[3][];
// matrix[0][0] = 10; // NullPointerException
```

The inner arrays must be created before accessing their elements.
"""
            },
            {
                "heading": "19. Time Complexity",
                "body": """
For a rectangular matrix with r rows and c columns:

| Operation | Time complexity |
|---|---|
| Access element | O(1) |
| Traverse all elements | O(r × c) |
| Sum all elements | O(r × c) |
| Transpose | O(r × c) |
| Matrix addition | O(r × c) |
| Matrix multiplication | O(r × c × p) for r×c and c×p matrices |

The complexity assumes ordinary indexed access and the standard algorithms.
"""
            },
            {
                "heading": "20. Important Matrix Programming Questions",
                "body": """
Practice these programs:

1. Read and display a matrix.
2. Find sum of all elements.
3. Find row-wise sum.
4. Find column-wise sum.
5. Add two matrices.
6. Subtract two matrices.
7. Multiply two matrices.
8. Find transpose.
9. Find main diagonal sum.
10. Find secondary diagonal sum.
11. Check symmetric matrix.
12. Check upper triangular matrix.
13. Check lower triangular matrix.
14. Find maximum and minimum elements.
15. Search for a particular value.
"""
            }
        ],
        "code": """import java.util.Arrays;

public class Main {
    public static void main(String[] args) {
        int[][] matrix = {
            {1, 2, 3},
            {4, 5, 6},
            {7, 8, 9}
        };

        System.out.println("Matrix:");

        int total = 0;

        for (int i = 0; i < matrix.length; i++) {
            for (int j = 0; j < matrix[i].length; j++) {
                System.out.print(matrix[i][j] + " ");
                total += matrix[i][j];
            }
            System.out.println();
        }

        System.out.println("Total Sum: " + total);

        int diagonalSum = 0;

        for (int i = 0; i < matrix.length; i++) {
            diagonalSum += matrix[i][i];
        }

        System.out.println("Main Diagonal Sum: " + diagonalSum);

        int[][] transpose = new int[3][3];

        for (int i = 0; i < matrix.length; i++) {
            for (int j = 0; j < matrix[i].length; j++) {
                transpose[j][i] = matrix[i][j];
            }
        }

        System.out.println("Transpose:");

        for (int[] row : transpose) {
            System.out.println(Arrays.toString(row));
        }
    }
}""",
        "output": """Matrix:
1 2 3
4 5 6
7 8 9
Total Sum: 45
Main Diagonal Sum: 15
Transpose:
[1, 4, 7]
[2, 5, 8]
[3, 6, 9]""",
        "diagram": """digraph TwoDArray {
    graph [rankdir=TB, bgcolor="transparent"];
    node [shape=record, style="filled", fillcolor="#263449", fontcolor="white", color="#7C9CCB"];

    A [label="{Matrix|{Row 0|{1|2|3}}|{Row 1|{4|5|6}}|{Row 2|{7|8|9}}}"];
}""",
        "related": [
            ("Introduction to Arrays", "arrays_intro"),
            ("One-Dimensional Arrays", "one_dimensional_array"),
            ("Multidimensional Arrays", "multidimensional_array"),
            ("Jagged Arrays", "jagged_arrays"),
            ("Array Operations and Utility Methods", "array_operations")
        ],
        "exam_points": [
            "A 2D array is an array of arrays.",
            "The first index represents a row.",
            "The second index represents a column.",
            "matrix.length gives the number of rows.",
            "matrix[i].length gives the length of row i.",
            "Matrix addition requires equal dimensions.",
            "Matrix multiplication requires columns of A to equal rows of B.",
            "Transpose changes an m × n matrix into an n × m matrix.",
            "Main diagonal condition: i == j.",
            "Secondary diagonal condition: i + j == n - 1.",
            "A symmetric matrix equals its transpose.",
            "Java supports rows of different lengths."
        ]
    }
}
