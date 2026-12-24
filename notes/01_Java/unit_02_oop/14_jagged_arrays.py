
NOTES = {
    "jagged_arrays": {
        "title": "Jagged Arrays in Java",
        "unit": "Unit II — Object-Oriented Programming",
        "sections": [
            {
                "heading": "1. What is a Jagged Array?",
                "body": """
A **jagged array** is a multidimensional array in which inner arrays can have different lengths.

In Java, a two-dimensional array is actually an array of references to other arrays. Therefore, every row can have a different number of elements.

Example:

```java
int[][] arr = {
    {10, 20, 30},
    {40, 50},
    {60}
};
```

Representation:

```text
Row 0: 10  20  30
Row 1: 40  50
Row 2: 60
```

This is also called an irregular or non-rectangular array.
"""
            },
            {
                "heading": "2. Difference Between Rectangular and Jagged Arrays",
                "body": """
**Rectangular array:**

Every row contains the same number of elements.

```java
int[][] arr = new int[3][3];
```

```text
0 0 0
0 0 0
0 0 0
```

**Jagged array:**

Rows can contain different numbers of elements.

```java
int[][] arr = {
    {1, 2, 3},
    {4, 5},
    {6}
};
```

```text
1 2 3
4 5
6
```

Important: Java does not have a separate jagged-array data type. Jagged arrays use ordinary multidimensional array syntax.
"""
            },
            {
                "heading": "3. Declaration of Jagged Array",
                "body": """
Syntax:

```java
dataType[][] arrayName;
```

Example:

```java
int[][] arr;
```

The declaration creates only an array reference variable. It does not create the array object.
"""
            },
            {
                "heading": "4. Creating a Jagged Array",
                "body": """
First create the outer array:

```java
int[][] arr = new int[3][];
```

Now create each row separately:

```java
arr[0] = new int[3];
arr[1] = new int[2];
arr[2] = new int[1];
```

The structure becomes:

```text
arr
 |
 +-- arr[0] -> [0, 0, 0]
 |
 +-- arr[1] -> [0, 0]
 |
 +-- arr[2] -> [0]
```

The inner arrays are separate array objects.
"""
            },
            {
                "heading": "5. Initializing a Jagged Array",
                "body": """
A jagged array can be initialized directly:

```java
int[][] arr = {
    {10, 20, 30},
    {40, 50},
    {60, 70, 80, 90}
};
```

The row lengths are:

```java
arr[0].length  // 3
arr[1].length  // 2
arr[2].length  // 4
```

The outer array length is 3.
"""
            },
            {
                "heading": "6. Accessing Elements",
                "body": """
Two indexes are used:

```java
arr[row][column]
```

Example:

```java
int[][] arr = {
    {10, 20, 30},
    {40, 50}
};

System.out.println(arr[1][0]);
```

Output:

```text
40
```

The selected column must exist in the selected row.
"""
            },
            {
                "heading": "7. Traversing a Jagged Array",
                "body": """
Use nested loops. The inner loop must use the length of the current row.

```java
for (int i = 0; i < arr.length; i++) {
    for (int j = 0; j < arr[i].length; j++) {
        System.out.print(arr[i][j] + " ");
    }
    System.out.println();
}
```

Avoid using `arr[0].length` for every row because other rows may have different lengths.
"""
            },
            {
                "heading": "8. Sum of All Elements",
                "body": """
To calculate the sum, visit all elements of all rows.

```java
int sum = 0;

for (int i = 0; i < arr.length; i++) {
    for (int j = 0; j < arr[i].length; j++) {
        sum += arr[i][j];
    }
}

System.out.println("Sum: " + sum);
```

Time complexity: O(N), where N is the total number of elements across all rows.
"""
            },
            {
                "heading": "9. Finding Maximum and Minimum",
                "body": """
Find the maximum and minimum by checking every existing element.

```java
Integer max = null;
Integer min = null;

for (int[] row : arr) {
    for (int value : row) {
        if (max == null || value > max) {
            max = value;
        }

        if (min == null || value < min) {
            min = value;
        }
    }
}
```

Using null initially allows this approach to handle an array that may contain empty rows, provided at least one element exists before the results are used.
"""
            },
            {
                "heading": "10. Applications of Jagged Arrays",
                "body": """
Jagged arrays are useful when each group contains a different number of elements.

Examples:

- Students having different numbers of subjects.
- Employees having different numbers of projects.
- Graph adjacency lists.
- Irregular tables.
- Data grouped by category with varying sizes.

They can avoid allocating unused positions in a rectangular array.
"""
            },
            {
                "heading": "11. Jagged Arrays and Memory",
                "body": """
A jagged array consists of an outer array and separate inner array objects.

Conceptually:

```text
Outer array
 |
 +-- Reference 0 ----> Inner array [10, 20, 30]
 |
 +-- Reference 1 ----> Inner array [40, 50]
 |
 +-- Reference 2 ----> Inner array [60]
```

The rows do not need to be adjacent in memory. Their physical placement is controlled by the JVM.
"""
            },
            {
                "heading": "12. Common Errors",
                "body": """
**1. Accessing a row that is null**

```java
int[][] arr = new int[2][];
// arr[0][0] = 10; // NullPointerException
```

**2. Using an invalid column index**

```java
int[][] arr = {{1, 2}, {3}};
// arr[1][1] is invalid.
```

**3. Assuming every row has equal length**

```java
for (int i = 0; i < arr.length; i++) {
    for (int j = 0; j < arr[i].length; j++) {
        System.out.println(arr[i][j]);
    }
}
```

Use each row's actual length.
"""
            },
            {
                "heading": "13. Jagged Array vs ArrayList",
                "body": """
| Feature | Jagged array | ArrayList |
|---|---|---|
| Structure | Array of arrays | Resizable list |
| Size | Each row has fixed length | List size can change |
| Index access | O(1) | O(1) typical |
| Primitive values | Directly supported | Uses wrapper types |
| Flexibility | Fixed inner lengths | Dynamic list operations |

Choose a jagged array when the group sizes are known or fixed. Choose collections when frequent resizing is needed.
"""
            },
            {
                "heading": "14. Time Complexity",
                "body": """
Let N be the total number of elements across all rows.

| Operation | Complexity |
|---|---|
| Access an existing element | O(1) |
| Traverse all elements | O(N) |
| Find sum | O(N) |
| Find maximum/minimum | O(N) |
| Search all elements | O(N) |

The total number of elements is the sum of all row lengths.
"""
            },
            {
                "heading": "15. Important Programming Questions",
                "body": """
1. Create a jagged array with three rows.
2. Read different numbers of elements in each row.
3. Display all elements.
4. Find the total sum.
5. Find row-wise sums.
6. Find the largest element.
7. Find the smallest element.
8. Search for a value.
9. Count even and odd values.
10. Find the row with the maximum sum.
11. Copy a jagged array.
12. Compare two jagged arrays.
"""
            }
        ],
        "code": """public class Main {
    public static void main(String[] args) {
        int[][] arr = {
            {10, 20, 30},
            {40, 50},
            {60, 70, 80, 90}
        };

        int total = 0;

        for (int i = 0; i < arr.length; i++) {
            int rowSum = 0;

            System.out.print("Row " + i + ": ");

            for (int j = 0; j < arr[i].length; j++) {
                System.out.print(arr[i][j] + " ");
                rowSum += arr[i][j];
                total += arr[i][j];
            }

            System.out.println("| Sum = " + rowSum);
        }

        System.out.println("Total Sum: " + total);
    }
}""",
        "output": """Row 0: 10 20 30 | Sum = 60
Row 1: 40 50 | Sum = 90
Row 2: 60 70 80 90 | Sum = 300
Total Sum: 450""",
        "diagram": """digraph JaggedArray {
    graph [rankdir=TB, bgcolor="transparent"];
    node [shape=record, style="filled", fillcolor="#263449", fontcolor="white", color="#7C9CCB"];

    A [label="{Outer Array|{Row 0|10|20|30}|{Row 1|40|50}|{Row 2|60|70|80|90}}"];
}""",
        "related": [
            ("Introduction to Arrays", "arrays_intro"),
            ("Two-Dimensional Arrays", "two_dimensional_array"),
            ("Multidimensional Arrays", "multidimensional_array"),
            ("Array of Objects", "array_of_objects"),
            ("Array Operations", "array_operations")
        ],
        "exam_points": [
            "Jagged arrays contain rows of different lengths.",
            "Java represents multidimensional arrays as arrays of arrays.",
            "A jagged array does not require a special data type.",
            "Each row has its own length.",
            "Use arr[i].length to traverse row i.",
            "An uninitialized inner array is null.",
            "Accessing an element through a null row causes NullPointerException.",
            "Jagged arrays can reduce unused space in irregular data.",
            "Traversal complexity is O(N), where N is the total element count."
        ]
    }
}
