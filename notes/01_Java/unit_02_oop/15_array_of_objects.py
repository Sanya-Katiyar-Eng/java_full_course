
NOTES = {
    "array_of_objects": {
        "title": "Array of Objects in Java",
        "unit": "Unit II — Object-Oriented Programming",
        "sections": [
            {
                "heading": "1. What is an Array of Objects?",
                "body": """
An **array of objects** is an array whose elements store references to objects of a class.

Example:

```java
Student[] students = new Student[3];
```

This creates an array capable of holding three Student references.

Important: It does not automatically create three Student objects. Initially, all three elements are null.
"""
            },
            {
                "heading": "2. Creating an Array of Objects",
                "body": """
First define a class:

```java
class Student {
    int rollNo;
    String name;
}
```

Create the array:

```java
Student[] students = new Student[3];
```

Create objects separately:

```java
students[0] = new Student();
students[1] = new Student();
students[2] = new Student();
```

Now each array element refers to a separate Student object.
"""
            },
            {
                "heading": "3. Initialization Using Constructors",
                "body": """
A parameterized constructor can initialize object data.

```java
class Student {
    int rollNo;
    String name;

    Student(int rollNo, String name) {
        this.rollNo = rollNo;
        this.name = name;
    }
}
```

Create and initialize the objects:

```java
Student[] students = {
    new Student(1, "Aman"),
    new Student(2, "Riya"),
    new Student(3, "Neha")
};
```

Each array position refers to a separately created Student object.
"""
            },
            {
                "heading": "4. Accessing Object Members",
                "body": """
Use the array index followed by the dot operator.

```java
students[0].name
students[1].rollNo
```

Example:

```java
System.out.println(students[0].name);
```

The array index selects an object reference. The dot operator accesses that object's members.
"""
            },
            {
                "heading": "5. Traversing an Array of Objects",
                "body": """
Use a normal for loop:

```java
for (int i = 0; i < students.length; i++) {
    System.out.println(students[i].name);
}
```

Or an enhanced for loop:

```java
for (Student s : students) {
    System.out.println(s.name);
}
```

These examples assume that every array element refers to a non-null Student object.
"""
            },
            {
                "heading": "6. Array of Objects and Null",
                "body": """
When an object array is created, its elements initially contain null.

```java
Student[] students = new Student[3];

System.out.println(students[0]);
```

Output:

```text
null
```

Trying to access a member through a null reference causes NullPointerException.

```java
// students[0].name; // NullPointerException
```

Create the Student object before accessing its members.
"""
            },
            {
                "heading": "7. Updating Object Data",
                "body": """
Object fields can be updated through an array reference.

```java
students[0].name = "Karan";
students[0].rollNo = 101;
```

This changes the state of the Student object referenced by students[0]. It does not change the array length.
"""
            },
            {
                "heading": "8. Passing an Object Array to a Method",
                "body": """
An array of objects can be passed to a method.

```java
static void display(Student[] students) {
    for (Student s : students) {
        System.out.println(s.name);
    }
}
```

Call:

```java
display(students);
```

Java passes the array reference by value. The method can modify the objects referenced by the array, but reassigning its local parameter does not reassign the caller's array variable.
"""
            },
            {
                "heading": "9. Returning an Array of Objects",
                "body": """
A method can return an array of objects.

```java
static Student[] createStudents() {
    return new Student[] {
        new Student(1, "Aman"),
        new Student(2, "Riya")
    };
}
```

Call:

```java
Student[] students = createStudents();
```

This is useful when a method needs to produce multiple objects.
"""
            },
            {
                "heading": "10. Searching an Array of Objects",
                "body": """
Objects can be searched using a field such as roll number or name.

```java
static Student search(Student[] students, int rollNo) {
    for (Student s : students) {
        if (s != null && s.rollNo == rollNo) {
            return s;
        }
    }

    return null;
}
```

The null check prevents accessing fields through a null reference.

For n students, linear search takes O(n) time in the worst case.
"""
            },
            {
                "heading": "11. Sorting an Array of Objects",
                "body": """
An object array can be sorted using Arrays.sort() with a comparator.

Example:

```java
import java.util.Arrays;
import java.util.Comparator;

Arrays.sort(students,
    Comparator.comparingInt(s -> s.rollNo)
);
```

This sorts students in ascending order of roll number.

The comparator must be compatible with the values being sorted. Null elements require an explicit null-handling strategy.
"""
            },
            {
                "heading": "12. Array of Objects vs Array of Primitive Values",
                "body": """
| Feature | Primitive array | Object array |
|---|---|---|
| Stores | Primitive values | Object references |
| Example | int[] | Student[] |
| Default element | 0 for int | null |
| Member access | arr[i] | arr[i].field |
| Object creation | Array creation | Array plus object creation |

An object array stores references, not complete inline object instances as its element values.
"""
            },
            {
                "heading": "13. Array of Objects and Memory",
                "body": """
Example:

```java
Student[] students = new Student[2];

students[0] = new Student(1, "Aman");
students[1] = new Student(2, "Riya");
```

Conceptual structure:

```text
students
   |
   v
+-----------+-----------+
| Reference | Reference |
+-----------+-----------+
      |           |
      v           v
  Student 1    Student 2
  rollNo: 1    rollNo: 2
  name: Aman   name: Riya
```

The array and Student objects are separate objects.
"""
            },
            {
                "heading": "14. Shallow Copy of an Object Array",
                "body": """
Using clone() or Arrays.copyOf() creates a new array but copies the object references.

```java
Student[] copy = students.clone();
```

The two arrays are different, but corresponding elements initially refer to the same Student objects.

Changing a field through one reference is visible through the other.

This is called a shallow copy.

A deep copy requires creating new Student objects and copying their data.
"""
            },
            {
                "heading": "15. Common Errors",
                "body": """
1. Creating the array but not the individual objects.
2. Accessing a null array element.
3. Using an invalid array index.
4. Confusing the array object with an individual object.
5. Assuming clone() creates copies of every Student object.
6. Sorting an object array without a valid ordering or comparator.
7. Forgetting null checks when null elements are allowed.
"""
            },
            {
                "heading": "16. Applications",
                "body": """
Arrays of objects are useful for storing collections of related records such as:

- Student records.
- Employee details.
- Product information.
- Book records.
- Bank account objects.
- Library management records.

For dynamically changing collections, ArrayList is often more convenient.
"""
            },
            {
                "heading": "17. Important Programming Questions",
                "body": """
Practice these programs:

1. Create an array of five Student objects.
2. Display all student records.
3. Search a student by roll number.
4. Find the student with the highest marks.
5. Sort students by marks.
6. Update a student's details.
7. Count students who passed.
8. Calculate average marks.
9. Copy an array of objects and explain shallow copying.
10. Demonstrate null references in an object array.
"""
            }
        ],
        "code": """class Student {
    int rollNo;
    String name;
    int marks;

    Student(int rollNo, String name, int marks) {
        this.rollNo = rollNo;
        this.name = name;
        this.marks = marks;
    }

    void display() {
        System.out.println(
            rollNo + " | " + name + " | " + marks
        );
    }
}

public class Main {
    public static void main(String[] args) {
        Student[] students = {
            new Student(1, "Aman", 85),
            new Student(2, "Riya", 92),
            new Student(3, "Neha", 78)
        };

        System.out.println("Student Records:");

        for (Student s : students) {
            s.display();
        }

        int highest = students[0].marks;
        String topper = students[0].name;

        for (Student s : students) {
            if (s.marks > highest) {
                highest = s.marks;
                topper = s.name;
            }
        }

        System.out.println("Topper: " + topper);
        System.out.println("Highest Marks: " + highest);
    }
}""",
        "output": """Student Records:
1 | Aman | 85
2 | Riya | 92
3 | Neha | 78
Topper: Riya
Highest Marks: 92""",
        "diagram": """digraph ObjectArray {
    graph [rankdir=TB, bgcolor="transparent"];
    node [shape=record, style="filled", fillcolor="#263449", fontcolor="white", color="#7C9CCB"];

    A [label="{Student[]|Reference 0|Reference 1|Reference 2}"];
    B [label="{Student Object|rollNo: 1|name: Aman}"];
    C [label="{Student Object|rollNo: 2|name: Riya}"];
    D [label="{Student Object|rollNo: 3|name: Neha}"];

    A -> B;
    A -> C;
    A -> D;
}""",
        "related": [
            ("Introduction to Arrays", "arrays_intro"),
            ("Classes in Java", "classes"),
            ("Objects in Java", "objects"),
            ("Constructors", "constructors"),
            ("Array Operations", "array_operations")
        ],
        "exam_points": [
            "An object array stores object references.",
            "Creating Student[] does not create Student objects.",
            "Default values of object array elements are null.",
            "The dot operator accesses object members.",
            "An array of objects can be passed to and returned from methods.",
            "Java uses pass-by-value for references.",
            "Arrays.sort() can sort objects using a Comparator.",
            "clone() creates a shallow copy of an object array.",
            "A deep copy requires copying the individual objects.",
            "Accessing a member through null causes NullPointerException."
        ]
    }
}
