
NOTES = {
    "array_operations": {
        "title": "Array Operations and Utility Methods in Java",
        "unit": "Unit II — Object-Oriented Programming",
        "sections": [
            {
                "heading": "1. Introduction to Array Operations",
                "body": """
Array operations are actions performed on array elements.

Important operations:

1. Traversal.
2. Insertion.
3. Deletion.
4. Searching.
5. Sorting.
6. Updating.
7. Merging.
8. Copying.
9. Reversing.
10. Comparing.

Some operations are provided by Java's `Arrays` utility class, while others require writing algorithms.
"""
            },
            {
                "heading": "2. Traversal",
                "body": """
Traversal means visiting each array element.

```java
int[] arr = {10, 20, 30};

for (int i = 0; i < arr.length; i++) {
    System.out.println(arr[i]);
}
```

Time complexity: O(n).

Enhanced for loop:

```java
for (int value : arr) {
    System.out.println(value);
}
```
"""
            },
            {
                "heading": "3. Insertion",
                "body": """
Arrays have fixed length, so insertion generally requires a new array with enough capacity.

Algorithm for insertion at position index:

1. Validate index and available capacity.
2. Shift elements right.
3. Insert the new value.
4. Increase logical size.

Example:

```text
Before: 10 20 30 40
Insert 99 at index 2

After:  10 20 99 30 40
```

Worst-case time complexity: O(n).
"""
            },
            {
                "heading": "4. Deletion",
                "body": """
Deletion from an array generally shifts later elements left.

Example:

```text
Before: 10 20 30 40 50
Delete index 2

After:  10 20 40 50
```

The array's physical length remains unchanged. The logical size is reduced.

Worst-case time complexity: O(n).
"""
            },
            {
                "heading": "5. Searching",
                "body": """
Searching means finding the position of a particular element.

**Linear Search:**

Checks each element sequentially.

Time complexity: O(n).

**Binary Search:**

Repeatedly divides the search range into halves.

Requirement: The array must be sorted according to the search order.

Time complexity: O(log n).

Java method:

```java
import java.util.Arrays;

int index = Arrays.binarySearch(arr, 30);
```

If the element is not found, the method returns a negative value that encodes the insertion point.
"""
            },
            {
                "heading": "6. Sorting",
                "body": """
Sorting arranges elements in ascending or descending order.

Ascending order:

```java
import java.util.Arrays;

int[] arr = {40, 10, 30, 20};

Arrays.sort(arr);

System.out.println(Arrays.toString(arr));
```

Output:

```text
[10, 20, 30, 40]
```

For descending order with Integer objects:

```java
Integer[] arr = {40, 10, 30, 20};

Arrays.sort(arr, java.util.Collections.reverseOrder());
```

The comparator overload for object arrays supports reverse ordering. Primitive arrays cannot use Collections.reverseOrder() directly.
"""
            },
            {
                "heading": "7. Updating",
                "body": """
Updating means replacing an existing value.

```java
int[] arr = {10, 20, 30};

arr[1] = 99;
```

Result:

```text
10 99 30
```

Time complexity: O(1), when the index is known and valid.
"""
            },
            {
                "heading": "8. Reversing",
                "body": """
Reversing changes the order of elements.

```java
int[] arr = {10, 20, 30, 40};

int left = 0;
int right = arr.length - 1;

while (left < right) {
    int temp = arr[left];
    arr[left] = arr[right];
    arr[right] = temp;

    left++;
    right--;
}
```

Result:

```text
40 30 20 10
```

Time complexity: O(n).

Auxiliary space: O(1).
"""
            },
            {
                "heading": "9. Merging Two Arrays",
                "body": """
Merging means combining two arrays into one array.

Example:

```text
A: 10 20 30
B: 40 50

Merged: 10 20 30 40 50
```

Java code:

```java
int[] a = {10, 20, 30};
int[] b = {40, 50};

int[] merged = new int[a.length + b.length];

System.arraycopy(a, 0, merged, 0, a.length);
System.arraycopy(b, 0, merged, a.length, b.length);
```

Time complexity: O(n + m).
"""
            },
            {
                "heading": "10. Copying Arrays",
                "body": """
Different ways to copy an array:

**1. Using Arrays.copyOf():**

```java
int[] copy = Arrays.copyOf(arr, arr.length);
```

**2. Using clone():**

```java
int[] copy = arr.clone();
```

**3. Using System.arraycopy():**

```java
System.arraycopy(arr, 0, copy, 0, arr.length);
```

All three create a separate primitive array when used with a primitive array.

For object arrays, these methods copy references rather than creating copies of the referenced objects.
"""
            },
            {
                "heading": "11. Comparing Arrays",
                "body": """
Use Arrays.equals() for one-dimensional array contents.

```java
int[] a = {1, 2, 3};
int[] b = {1, 2, 3};

System.out.println(Arrays.equals(a, b));
```

Output:

```text
true
```

Use Arrays.deepEquals() for nested arrays.

```java
int[][] x = {{1, 2}, {3, 4}};
int[][] y = {{1, 2}, {3, 4}};

System.out.println(Arrays.deepEquals(x, y));
```

Output:

```text
true
```

The `==` operator compares references, not array contents.
"""
            },
            {
                "heading": "12. Arrays.toString()",
                "body": """
Arrays.toString() produces a readable string representation of a one-dimensional array.

```java
int[] arr = {10, 20, 30};

System.out.println(Arrays.toString(arr));
```

Output:

```text
[10, 20, 30]
```

Without this method, printing the array reference directly does not display its elements in this format.
"""
            },
            {
                "heading": "13. Arrays.deepToString()",
                "body": """
For nested arrays, use Arrays.deepToString().

```java
int[][] arr = {
    {1, 2},
    {3, 4}
};

System.out.println(Arrays.deepToString(arr));
```

Output:

```text
[[1, 2], [3, 4]]
```

Arrays.toString() on a nested array does not recursively display all nested element values.
"""
            },
            {
                "heading": "14. Arrays.fill()",
                "body": """
Arrays.fill() assigns the same value to all elements or to a specified range.

```java
int[] arr = new int[5];

Arrays.fill(arr, 10);

System.out.println(Arrays.toString(arr));
```

Output:

```text
[10, 10, 10, 10, 10]
```

Range form:

```java
Arrays.fill(arr, 1, 4, 99);
```

The range includes the starting index and excludes the ending index.
"""
            },
            {
                "heading": "15. Arrays.copyOfRange()",
                "body": """
This method copies a selected range of elements.

```java
int[] arr = {10, 20, 30, 40, 50};

int[] copy = Arrays.copyOfRange(arr, 1, 4);

System.out.println(Arrays.toString(copy));
```

Output:

```text
[20, 30, 40]
```

The starting index is included and the ending index is excluded.
"""
            },
            {
                "heading": "16. Arrays.equals() and deepEquals()",
                "body": """
`Arrays.equals()` compares corresponding elements in one-dimensional arrays.

`Arrays.deepEquals()` compares nested array contents recursively.

Example:

```java
int[][] a = {{1, 2}, {3, 4}};
int[][] b = {{1, 2}, {3, 4}};

System.out.println(Arrays.equals(a, b));
System.out.println(Arrays.deepEquals(a, b));
```

Output:

```text
false
true
```

The outer elements of a and b are different inner-array references, so Arrays.equals() does not perform a recursive comparison.
"""
            },
            {
                "heading": "17. Arrays.asList()",
                "body": """
Arrays.asList() creates a fixed-size list backed by the supplied object array.

```java
String[] names = {"Aman", "Riya", "Neha"};

java.util.List<String> list = Arrays.asList(names);

System.out.println(list);
```

The list supports replacing elements, but does not support changing its size through add() or remove().

Changes to the list's elements are reflected in the backing array.

Important: With a primitive array such as int[], Arrays.asList(arr) treats the entire primitive array as one list element rather than creating a List<Integer> of its values.
"""
            },
            {
                "heading": "18. Arrays.parallelSort()",
                "body": """
Arrays.parallelSort() sorts arrays using a parallel sorting implementation when appropriate.

Example:

```java
int[] arr = {50, 20, 40, 10, 30};

Arrays.parallelSort(arr);

System.out.println(Arrays.toString(arr));
```

Output:

```text
[10, 20, 30, 40, 50]
```

Parallel sorting can be useful for large arrays, but its actual performance depends on data size and the runtime environment.
"""
            },
            {
                "heading": "19. Arrays.binarySearch()",
                "body": """
Binary search is available through the Arrays class.

```java
int[] arr = {10, 20, 30, 40, 50};

int index = Arrays.binarySearch(arr, 30);

System.out.println(index);
```

Output:

```text
2
```

The array must be sorted before the search. If duplicates exist, the exact matching index returned is not guaranteed to be the first occurrence.
"""
            },
            {
                "heading": "20. System.arraycopy()",
                "body": """
System.arraycopy() copies elements between arrays.

Syntax:

```java
System.arraycopy(
    source,
    sourcePosition,
    destination,
    destinationPosition,
    length
);
```

Example:

```java
int[] source = {10, 20, 30, 40};
int[] destination = new int[4];

System.arraycopy(source, 0, destination, 0, source.length);
```

It is a native Java operation and handles overlapping regions safely.
"""
            },
            {
                "heading": "21. Array Operations Complexity",
                "body": """
| Operation | Typical complexity |
|---|---|
| Access | O(1) |
| Update | O(1) |
| Traversal | O(n) |
| Linear search | O(n) |
| Binary search | O(log n) |
| Reverse | O(n) |
| Merge two arrays | O(n + m) |
| Copy an array | O(n) |
| Insert at beginning | O(n) |
| Delete at beginning | O(n) |

Sorting complexity depends on the algorithm and Java implementation. Do not assume every sorting method has the same complexity.
"""
            },
            {
                "heading": "22. Important Programming Questions",
                "body": """
Practice:

1. Insert an element at a given position.
2. Delete an element at a given position.
3. Reverse an array.
4. Merge two arrays.
5. Find duplicate values.
6. Remove duplicates.
7. Find the second largest element.
8. Rotate an array.
9. Move all zeros to the end.
10. Find the frequency of each element.
11. Compare two arrays.
12. Copy an array.
13. Sort in ascending order.
14. Sort in descending order.
15. Search using binary search.
"""
            }
        ],
        "code": """import java.util.Arrays;

public class Main {
    public static void main(String[] args) {
        int[] arr = {40, 10, 30, 20};

        System.out.println("Original: " + Arrays.toString(arr));

        Arrays.sort(arr);
        System.out.println("Sorted: " + Arrays.toString(arr));

        int[] copy = Arrays.copyOf(arr, arr.length);
        System.out.println("Copied: " + Arrays.toString(copy));

        Arrays.fill(copy, 1, 3, 99);
        System.out.println("After Fill: " + Arrays.toString(copy));

        System.out.println("Arrays Equal: " + Arrays.equals(arr, copy));

        int index = Arrays.binarySearch(arr, 30);
        System.out.println("Index of 30: " + index);

        int[] range = Arrays.copyOfRange(arr, 1, 3);
        System.out.println("Range Copy: " + Arrays.toString(range));
    }
}""",
        "output": """Original: [40, 10, 30, 20]
Sorted: [10, 20, 30, 40]
Copied: [10, 20, 30, 40]
After Fill: [10, 99, 99, 40]
Arrays Equal: false
Index of 30: 2
Range Copy: [20, 30]""",
        "diagram": """digraph ArrayOperations {
    graph [rankdir=TB, bgcolor="transparent"];
    node [shape=box, style="rounded,filled", fillcolor="#263449", fontcolor="white", color="#7C9CCB"];
    edge [color="#9CA3AF"];

    A [label="Array"];
    B [label="Traversal"];
    C [label="Searching"];
    D [label="Sorting"];
    E [label="Insertion / Deletion"];
    F [label="Copy / Merge"];
    G [label="Result"];

    A -> B;
    A -> C;
    A -> D;
    A -> E;
    A -> F;
    B -> G;
    C -> G;
    D -> G;
    E -> G;
    F -> G;
}""",
        "related": [
            ("Introduction to Arrays", "arrays_intro"),
            ("One-Dimensional Arrays", "one_dimensional_array"),
            ("Two-Dimensional Arrays", "two_dimensional_array"),
            ("Jagged Arrays", "jagged_arrays"),
            ("Array of Objects", "array_of_objects")
        ],
        "exam_points": [
            "Arrays have fixed physical length.",
            "Insertion and deletion may require shifting elements.",
            "Arrays.sort() sorts array elements.",
            "Arrays.binarySearch() requires sorted input.",
            "Arrays.copyOf() creates a new array.",
            "System.arraycopy() copies a selected number of elements.",
            "Arrays.fill() fills an array or range.",
            "Arrays.toString() displays one-dimensional contents.",
            "Arrays.deepToString() displays nested array contents.",
            "Arrays.equals() compares one-dimensional contents.",
            "Arrays.deepEquals() compares nested array contents.",
            "Arrays.asList() returns a fixed-size list backed by an object array.",
            "Arrays.parallelSort() supports parallel sorting.",
            "The == operator compares array references."
        ]
    }
}
