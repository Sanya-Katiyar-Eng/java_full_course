
NOTES = {
    "string_array_problems": {
        "title": "String and Array Programming Problems",
        "unit": "Unit II — Object-Oriented Programming",
        "sections": [
            {
                "heading": "1. Introduction",
                "body": """
String and array problems are important for Java practical examinations,
placement tests, CUET PG MCA and programming interviews.

These problems combine:
- String handling
- Array traversal
- Loops and conditional statements
- Character and number manipulation
- Searching and sorting
- Built-in methods

In Java, a String is an object of the String class, whereas an array
is a fixed-size data structure that stores elements of the same type.
"""
            },
            {
                "heading": "2. Reverse a String",
                "body": """
A string can be reversed by traversing it from the last character
to the first character.

**Logic:**
1. Read the original string.
2. Start a loop from `length() - 1`.
3. Append each character to a new string.
4. Display the reversed string.

Time Complexity: O(n)
"""
            },
            {
                "heading": "3. Check Palindrome String",
                "body": """
A palindrome is a string that reads the same forward and backward.

Examples:
- MADAM
- LEVEL
- RADAR

**Logic:**
1. Reverse the original string.
2. Compare the original and reversed strings.
3. If both are equal, the string is a palindrome.

For case-insensitive comparison, convert both strings to the same case.
"""
            },
            {
                "heading": "4. Count Vowels and Consonants",
                "body": """
Vowels in English are A, E, I, O and U. Other alphabetic characters
are treated as consonants.

**Logic:**
1. Read a string.
2. Convert it to lowercase.
3. Traverse each character.
4. Check whether the character is an alphabet.
5. Check whether it is a vowel or consonant.
6. Increase the appropriate counter.

Spaces, digits and special characters are not counted.
"""
            },
            {
                "heading": "5. Count Character Frequency",
                "body": """
Character frequency means the number of times a character occurs
in a string.

Example:

Input: banana

- b = 1
- a = 3
- n = 2

A frequency array of size 256 can store counts for standard
ASCII characters.

Time Complexity: O(n)
"""
            },
            {
                "heading": "6. Check Anagram Strings",
                "body": """
Two strings are anagrams if they contain the same characters
with the same frequencies, but possibly in a different order.

Example:
- LISTEN
- SILENT

**Approach:**
1. Convert both strings to lowercase.
2. Remove spaces if required.
3. Convert both strings into character arrays.
4. Sort both arrays.
5. Compare the sorted arrays.

If both arrays are equal, the strings are anagrams.

Time Complexity: O(n log n) because of sorting.
"""
            },
            {
                "heading": "7. Find Largest and Smallest Array Elements",
                "body": """
To find the largest and smallest elements:

1. Assume the first element is both minimum and maximum.
2. Traverse the remaining elements.
3. Update maximum if a larger value is found.
4. Update minimum if a smaller value is found.

Time Complexity: O(n)
Space Complexity: O(1)
"""
            },
            {
                "heading": "8. Find Second Largest Element",
                "body": """
The second largest distinct element is the largest value
that is smaller than the maximum.

Maintain two variables:
- largest
- secondLargest

Update them while traversing the array.

Important: Handle arrays containing duplicate values and arrays
without a second distinct largest element.
"""
            },
            {
                "heading": "9. Linear Search in an Array",
                "body": """
Linear search checks each element one by one until the required
element is found.

**Steps:**
1. Start from index 0.
2. Compare each element with the target.
3. If equal, return the index.
4. If the loop finishes, the element is not present.

Best-case time complexity: O(1)
Worst-case time complexity: O(n)
"""
            },
            {
                "heading": "10. Sort an Array",
                "body": """
Bubble sort repeatedly compares adjacent elements and swaps
them when they are in the wrong order.

For ascending order:
- Compare arr[j] and arr[j + 1].
- Swap if arr[j] is greater.
- Repeat until the array is sorted.

Worst-case time complexity: O(n²).

Java also provides `Arrays.sort()` for sorting arrays.
"""
            },
            {
                "heading": "11. Merge Two Arrays",
                "body": """
Merging means combining the elements of two arrays into one array.

If the first array has m elements and the second has n elements,
the merged array has m + n elements.

The first array's elements are copied first, followed by
the second array's elements.

Time Complexity: O(m + n)
"""
            },
            {
                "heading": "12. Remove Duplicate Elements",
                "body": """
Duplicate elements are values that occur more than once.

One simple approach:
1. Create a temporary array.
2. Traverse the original array.
3. Check whether the current element already exists in the
   temporary array.
4. Add it only if it is not already present.

This approach preserves the original order of first occurrences.

For a sorted array, duplicates can also be removed efficiently
using two pointers.
"""
            },
            {
                "heading": "13. Two-Dimensional Array Problems",
                "body": """
A two-dimensional array is commonly used to represent a matrix.

Important programming problems include:
- Matrix addition
- Matrix subtraction
- Matrix multiplication
- Matrix transpose
- Sum of diagonal elements
- Sum of each row and column

For matrix multiplication, the number of columns in the first
matrix must equal the number of rows in the second matrix.
"""
            },
            {
                "heading": "14. Important Java Built-in Methods",
                "body": """
**String methods:**

| Method | Purpose |
|---|---|
| `length()` | Returns string length |
| `charAt(index)` | Returns character at an index |
| `substring()` | Extracts part of a string |
| `equals()` | Compares string contents |
| `equalsIgnoreCase()` | Compares without case sensitivity |
| `toLowerCase()` | Converts to lowercase |
| `toUpperCase()` | Converts to uppercase |
| `trim()` | Removes leading and trailing spaces |
| `replace()` | Replaces characters or sequences |
| `contains()` | Checks whether a sequence exists |
| `indexOf()` | Finds the first occurrence |
| `split()` | Splits a string into parts |
| `toCharArray()` | Converts string into character array |

**Arrays utility methods:**

| Method | Purpose |
|---|---|
| `Arrays.sort()` | Sorts an array |
| `Arrays.toString()` | Converts array representation to a string |
| `Arrays.equals()` | Compares array contents |
| `Arrays.fill()` | Fills an array with a value |
| `Arrays.copyOf()` | Copies an array |
| `Arrays.binarySearch()` | Searches a sorted array |
"""
            }
        ],
        "code": r'''import java.util.Arrays;

public class StringArrayProblems {

    public static void main(String[] args) {

        // 1. Reverse a String
        String text = "Java";
        String reverse = "";

        for (int i = text.length() - 1; i >= 0; i--) {
            reverse += text.charAt(i);
        }

        System.out.println("Reverse: " + reverse);

        // 2. Check Palindrome
        String word = "MADAM";
        String reversed = "";

        for (int i = word.length() - 1; i >= 0; i--) {
            reversed += word.charAt(i);
        }

        if (word.equals(reversed)) {
            System.out.println("Palindrome: Yes");
        } else {
            System.out.println("Palindrome: No");
        }

        // 3. Count Vowels and Consonants
        String sentence = "Java Programming";
        int vowels = 0;
        int consonants = 0;

        for (int i = 0; i < sentence.length(); i++) {
            char ch = Character.toLowerCase(sentence.charAt(i));

            if (ch >= 'a' && ch <= 'z') {
                if (ch == 'a' || ch == 'e' || ch == 'i'
                        || ch == 'o' || ch == 'u') {
                    vowels++;
                } else {
                    consonants++;
                }
            }
        }

        System.out.println("Vowels: " + vowels);
        System.out.println("Consonants: " + consonants);

        // 4. Find Largest and Smallest
        int[] numbers = {10, 40, 20, 5, 30};

        int largest = numbers[0];
        int smallest = numbers[0];

        for (int num : numbers) {
            if (num > largest) {
                largest = num;
            }

            if (num < smallest) {
                smallest = num;
            }
        }

        System.out.println("Largest: " + largest);
        System.out.println("Smallest: " + smallest);

        // 5. Find Second Largest Distinct Element
        int secondLargest = Integer.MIN_VALUE;
        largest = Integer.MIN_VALUE;

        for (int num : numbers) {
            if (num > largest) {
                secondLargest = largest;
                largest = num;
            } else if (num > secondLargest && num < largest) {
                secondLargest = num;
            }
        }

        if (secondLargest == Integer.MIN_VALUE) {
            System.out.println("Second largest not available");
        } else {
            System.out.println("Second Largest: " + secondLargest);
        }

        // 6. Linear Search
        int target = 20;
        int position = -1;

        for (int i = 0; i < numbers.length; i++) {
            if (numbers[i] == target) {
                position = i;
                break;
            }
        }

        System.out.println("Search Index: " + position);

        // 7. Sort Array
        int[] values = {5, 2, 8, 1, 3};
        Arrays.sort(values);

        System.out.println("Sorted: " + Arrays.toString(values));

        // 8. Merge Two Arrays
        int[] first = {1, 2, 3};
        int[] second = {4, 5, 6};
        int[] merged = new int[first.length + second.length];

        for (int i = 0; i < first.length; i++) {
            merged[i] = first[i];
        }

        for (int i = 0; i < second.length; i++) {
            merged[first.length + i] = second[i];
        }

        System.out.println("Merged: " + Arrays.toString(merged));
    }
}''',
        "output": """Reverse: avaJ
Palindrome: Yes
Vowels: 5
Consonants: 10
Largest: 40
Smallest: 5
Second Largest: 30
Search Index: 2
Sorted: [1, 2, 3, 5, 8]
Merged: [1, 2, 3, 4, 5, 6]""",
        "diagram": r"""
digraph StringArrayProblems {
    rankdir=TB;
    node [shape=box, style="rounded"];

    A [label="String and Array Problems"];
    B [label="String Problems"];
    C [label="Array Problems"];

    A -> B;
    A -> C;

    B1 [label="Reverse String"];
    B2 [label="Palindrome"];
    B3 [label="Vowels and Frequency"];
    B4 [label="Anagram"];

    C1 [label="Min and Max"];
    C2 [label="Searching"];
    C3 [label="Sorting"];
    C4 [label="Merge and Duplicates"];
    C5 [label="Matrix Operations"];

    B -> B1;
    B -> B2;
    B -> B3;
    B -> B4;

    C -> C1;
    C -> C2;
    C -> C3;
    C -> C4;
    C -> C5;
}
""",
        "related": [
            ("Introduction to Strings", "strings_intro"),
            ("String Methods", "string_methods"),
            ("String Comparison", "string_comparison"),
            ("String Immutability", "string_immutability"),
            ("Arrays Introduction", "arrays_intro"),
            ("Array Operations", "array_operations")
        ],
        "exam_points": [
            "String is an immutable class in Java.",
            "String length is obtained using length(), while array length is a field: array.length.",
            "String comparison should generally use equals(), not ==.",
            "Arrays.sort() sorts an array.",
            "Linear search has O(n) worst-case time complexity.",
            "Binary search requires sorted data.",
            "An anagram contains the same characters with the same frequencies.",
            "A palindrome reads the same forward and backward.",
            "Array size is fixed after creation.",
            "Matrix multiplication requires compatible dimensions."
        ]
    }
}
