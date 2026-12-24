
NOTES = {
    "one_dimensional_array": {
        "title": "One-Dimensional Arrays in Java",
        "unit": "Unit II — Object-Oriented Programming",
        "sections": [
            {
                "heading": "1. What is a One-Dimensional Array?",
                "body": """
A one-dimensional array stores elements in a single indexed sequence.

Example:

```java
int[] numbers = {10, 20, 30, 40, 50};
```

Each element is accessed using one index.

```text
Index:    0   1   2   3   4
Value:   10  20  30  40  50
```
"""
            },
            {
                "heading": "2. Declaration and Initialization",
                "body": """
Different ways to declare and initialize an array:

```java
int[] arr;
arr = new int[5];
```

Direct initialization:

```java
int[] arr = {10, 20, 30, 40};
```

Using new with an initializer:

```java
int[] arr = new int[]{10, 20, 30};
```

An array initializer without an explicit array creation expression is permitted directly in a declaration, not as a standalone assignment expression.
"""
            },
            {
                "heading": "3. Accessing Array Elements",
                "body": """
Array elements are accessed using their indexes.

```java
int[] arr = {10, 20, 30};

System.out.println(arr[0]);
System.out.println(arr[1]);
System.out.println(arr[2]);
```

Output:

```text
10
20
30
```

The last valid index is `arr.length - 1`.
"""
            },
            {
                "heading": "4. Updating Array Elements",
                "body": """
Array elements can be updated using an index.

```java
int[] arr = {10, 20, 30};

arr[1] = 99;

System.out.println(arr[1]);
```

Output:

```text
99
```

The size of the array does not change when an element is updated.
"""
            },
            {
                "heading": "5. Traversing an Array",
                "body": """
Traversal means visiting every element.

**For loop:**

```java
int[] arr = {10, 20, 30};

for (int i = 0; i < arr.length; i++) {
    System.out.println(arr[i]);
}
```

**Enhanced for loop:**

```java
for (int value : arr) {
    System.out.println(value);
}
```

An indexed loop is useful when the position is required. An enhanced for loop is useful when only the values are needed.
"""
            },
            {
                "heading": "6. Finding Sum and Average",
                "body": """
To calculate the sum, add all elements.

```java
int[] arr = {10, 20, 30, 40};
int sum = 0;

for (int value : arr) {
    sum += value;
}

double average = (double) sum / arr.length;
```

Output values:

```text
Sum = 100
Average = 25.0
```

The cast to double prevents integer division.
"""
            },
            {
                "heading": "7. Finding Maximum and Minimum",
                "body": """
The maximum and minimum elements can be found by scanning the array.

```java
int[] arr = {12, 45, 7, 89, 23};

int max = arr[0];
int min = arr[0];

for (int i = 1; i < arr.length; i++) {
    if (arr[i] > max) {
        max = arr[i];
    }

    if (arr[i] < min) {
        min = arr[i];
    }
}
```

Time complexity: O(n).

This example assumes the array contains at least one element.
"""
            },
            {
                "heading": "8. Linear Search",
                "body": """
Linear search checks elements one by one until the target is found or the array ends.

Algorithm:

1. Start from index 0.
2. Compare the current element with the target.
3. If equal, return the index.
4. Otherwise, move to the next element.
5. If no match is found, return -1.

```java
static int linearSearch(int[] arr, int key) {
    for (int i = 0; i < arr.length; i++) {
        if (arr[i] == key) {
            return i;
        }
    }

    return -1;
}
```

Best case: O(1).

Worst case: O(n).
"""
            },
            {
                "heading": "9. Binary Search",
                "body": """
Binary search repeatedly divides a sorted search interval into halves.

It requires sorted data and a suitable ordering.

```java
static int binarySearch(int[] arr, int key) {
    int low = 0;
    int high = arr.length - 1;

    while (low <= high) {
        int mid = low + (high - low) / 2;

        if (arr[mid] == key) {
            return mid;
        } else if (arr[mid] < key) {
            low = mid + 1;
        } else {
            high = mid - 1;
        }
    }

    return -1;
}
```

Time complexity:

- Best case: O(1).
- Worst case: O(log n).

Binary search on an unsorted array is not reliable.
"""
            },
            {
                "heading": "10. Inserting an Element",
                "body": """
Java arrays have fixed length. Insertion at a position therefore requires a new array if additional capacity is needed.

For an array with one extra available position, elements are shifted to the right.

Example:

```text
Original: 10 20 30 40
Insert 99 at index 2

Result:   10 20 99 30 40
```

Algorithm:

1. Check that the insertion index is valid.
2. Shift elements right, starting from the last occupied position.
3. Place the new value at the requested index.
4. Increase the logical size.

Time complexity: O(n) in the worst case.
"""
            },
            {
                "heading": "11. Deleting an Element",
                "body": """
Deletion from an array generally requires shifting later elements to the left.

Example:

```text
Original: 10 20 30 40 50
Delete index 2

Result:   10 20 40 50
```

Algorithm:

1. Validate the index.
2. Shift subsequent elements one position left.
3. Decrease the logical size.

The physical array length does not automatically decrease. Only the logical number of stored elements changes.

Time complexity: O(n) in the worst case.
"""
            },
            {
                "heading": "12. Reversing an Array",
                "body": """
An array can be reversed in place using two pointers.

```java
static void reverse(int[] arr) {
    int left = 0;
    int right = arr.length - 1;

    while (left < right) {
        int temp = arr[left];
        arr[left] = arr[right];
        arr[right] = temp;

        left++;
        right--;
    }
}
```

Example:

```text
Before: 10 20 30 40 50
After:  50 40 30 20 10
```

Time complexity: O(n).

Auxiliary space: O(1).
"""
            },
            {
                "heading": "13. Sorting an Array",
                "body": """
Sorting arranges elements in ascending or descending order.

Java provides:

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

For an integer array, Arrays.sort() uses an optimized sorting implementation. Its implementation details can vary by Java version and array type.
"""
            },
            {
                "heading": "14. Frequency of Elements",
                "body": """
Frequency means how many times an element occurs.

Example:

```java
int[] arr = {10, 20, 10, 30, 20, 10};

int count = 0;

for (int value : arr) {
    if (value == 10) {
        count++;
    }
}

System.out.println(count);
```

Output:

```text
3
```

For counting the frequency of every distinct value, nested loops or a map can be used, depending on the data and requirements.
"""
            },
            {
                "heading": "15. Second Largest Element",
                "body": """
The second largest distinct element can be found in one traversal by tracking the largest and second largest values.

Important: The algorithm must handle duplicate values and arrays containing fewer than two distinct values.

```java
static int secondLargest(int[] arr) {
    Integer largest = null;
    Integer second = null;

    for (int value : arr) {
        if (largest == null || value > largest) {
            if (largest != null) {
                second = largest;
            }
            largest = value;
        } else if (value != largest &&
                   (second == null || value > second)) {
            second = value;
        }
    }

    if (second == null) {
        throw new IllegalArgumentException(
            "No second distinct largest element"
        );
    }

    return second;
}
```

Time complexity: O(n).
"""
            },
            {
                "heading": "16. Array Rotation",
                "body": """
Rotation moves elements towards the left or right by a specified number of positions.

Example: Left rotation by one position.

```text
Before: 10 20 30 40 50
After:  20 30 40 50 10
```

Right rotation by one position:

```text
Before: 10 20 30 40 50
After:  50 10 20 30 40
```

A common efficient approach uses reversal operations.

For an array of n elements, normalize k using k % n, taking care when n is zero.
"""
            },
            {
                "heading": "17. Two Arrays and Equality",
                "body": """
To compare array contents, use Arrays.equals() for one-dimensional arrays.

```java
import java.util.Arrays;

int[] a = {1, 2, 3};
int[] b = {1, 2, 3};

System.out.println(Arrays.equals(a, b));
```

Output:

```text
true
```

The `==` operator compares whether two array references refer to the same object, not whether their contents are equal.
"""
            },
            {
                "heading": "18. Time Complexity Summary",
                "body": """
| Operation | Time complexity |
|---|---|
| Access | O(1) |
| Update | O(1) |
| Traversal | O(n) |
| Linear search | O(n) |
| Binary search | O(log n) |
| Reverse | O(n) |
| Find max/min | O(n) |
| Insert at beginning | O(n) |
| Delete at beginning | O(n) |
| Copy entire array | O(n) |

These are standard complexity estimates for the algorithms described.
"""
            },
            {
                "heading": "19. Common Array Programming Problems",
                "body": """
Important practice problems:

1. Find sum of array elements.
2. Find average.
3. Find maximum and minimum.
4. Search for an element.
5. Reverse an array.
6. Sort an array.
7. Find the second largest distinct element.
8. Count even and odd numbers.
9. Count positive, negative and zero values.
10. Remove duplicates.
11. Merge two arrays.
12. Rotate an array.
13. Find missing number in a suitable sequence.
14. Find duplicate elements.
15. Move all zeros to the end.
16. Find pairs with a given sum.

These are common programming and aptitude-style array problems.
"""
            }
        ],
        "code": """import java.util.Arrays;

public class Main {
    static int linearSearch(int[] arr, int key) {
        for (int i = 0; i < arr.length; i++) {
            if (arr[i] == key) {
                return i;
            }
        }
        return -1;
    }

    static void reverse(int[] arr) {
        int left = 0;
        int right = arr.length - 1;

        while (left < right) {
            int temp = arr[left];
            arr[left] = arr[right];
            arr[right] = temp;
            left++;
            right--;
        }
    }

    public static void main(String[] args) {
        int[] arr = {10, 20, 30, 40, 50};

        int sum = 0;
        for (int value : arr) {
            sum += value;
        }

        System.out.println("Sum: " + sum);
        System.out.println("Search 30: " + linearSearch(arr, 30));

        reverse(arr);
        System.out.println("Reversed: " + Arrays.toString(arr));
    }
}""",
        "output": """Sum: 150
Search 30: 2
Reversed: [50, 40, 30, 20, 10]""",
        "diagram": """digraph OneDimensionalArray {
    graph [rankdir=TB, bgcolor="transparent"];
    node [shape=box, style="rounded,filled", fillcolor="#263449", fontcolor="white", color="#7C9CCB"];
    edge [color="#9CA3AF"];

    A [label="Start at index 0"];
    B [label="Visit current element"];
    C [label="More elements?"];
    D [label="Move to next index"];
    E [label="Traversal complete"];

    A -> B;
    B -> C;
    C -> D [label=" Yes "];
    D -> B;
    C -> E [label=" No "];
}""",
        "related": [
            ("Introduction to Arrays", "arrays_intro"),
            ("Two-Dimensional Arrays", "two_dimensional_array"),
            ("Array Operations and Utility Methods", "array_operations"),
            ("Introduction to Searching", "array_operations")
        ],
        "exam_points": [
            "One-dimensional arrays use one index.",
            "Array indexes start at zero.",
            "Linear search worst-case complexity is O(n).",
            "Binary search requires sorted input.",
            "Binary search worst-case complexity is O(log n).",
            "Access by index takes O(1).",
            "Insertion and deletion may require shifting.",
            "Reversing in place uses O(1) auxiliary space.",
            "Arrays.sort() sorts array elements.",
            "Arrays.equals() compares array contents.",
            "The == operator compares array references.",
            "The second largest distinct value may not exist."
        ]
    }
}
