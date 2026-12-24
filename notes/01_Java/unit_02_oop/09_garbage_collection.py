
NOTES = {
    "garbage_collection": {
        "title": "Garbage Collection in Java",
        "unit": "Unit II — Object-Oriented Programming",
        "sections": [
            {
                "heading": "1. What is Garbage Collection?",
                "body": """
Garbage Collection (GC) is the automatic memory management process used by Java to reclaim heap memory occupied by objects that are no longer reachable by the application.

Java programmers normally do not need to manually free object memory.

The JVM's garbage collector manages reclaiming eligible heap objects.

Main objectives:

- Reclaim unused heap memory.
- Reduce the need for manual memory deallocation.
- Help prevent certain memory-management errors.
- Improve memory utilization.
"""
            },
            {
                "heading": "2. Why is Garbage Collection Required?",
                "body": """
Objects are created dynamically during program execution. If memory occupied by objects that are no longer needed is never reclaimed, the application may eventually run out of available heap memory.

In languages with manual memory management, programmers may need to explicitly release allocated memory.

Java automates heap memory reclamation through garbage collection.

However, garbage collection does not guarantee that an application can never have memory leaks or run out of memory.
"""
            },
            {
                "heading": "3. Heap Memory and Garbage Collection",
                "body": """
The heap is the JVM runtime area from which memory for objects and arrays is allocated.

Garbage collection primarily manages reclaiming heap memory.

Example:

```java
Student s1 = new Student();
```

The object is typically allocated in the heap, while the reference variable may be part of a method's local execution frame.

When an object is no longer reachable from any live reference path, it becomes eligible for garbage collection.
"""
            },
            {
                "heading": "4. When Does an Object Become Eligible for GC?",
                "body": """
An object becomes eligible for garbage collection when it is no longer reachable from any live GC root.

Common situations include:

**A. Assigning null**

```java
Student s1 = new Student();
s1 = null;
```

If no other reference reaches the object, it becomes eligible.

**B. Reassigning a reference**

```java
Student s1 = new Student();
s1 = new Student();
```

The first object may become eligible if no other reference points to it.

**C. Local reference goes out of scope**

When a method finishes, its local references are no longer part of the active execution frame. Objects reachable only through those references may become eligible.

Eligibility does not mean immediate collection.
"""
            },
            {
                "heading": "5. Multiple References to an Object",
                "body": """
An object is not eligible for garbage collection merely because one reference is removed.

Example:

```java
Student s1 = new Student();
Student s2 = s1;

s1 = null;
```

The object is still reachable through s2.

Only when no live reference path reaches the object does it become eligible for collection.
"""
            },
            {
                "heading": "6. Island of Isolation",
                "body": """
An island of isolation is a group of objects that refer to one another but cannot be reached from any GC root.

Even though these objects have references between themselves, the group can become eligible for garbage collection.

Example:

```java
class Test {
    Test ref;
}

Test a = new Test();
Test b = new Test();

a.ref = b;
b.ref = a;

a = null;
b = null;
```

The two objects refer to each other, but no live external reference reaches them. Therefore, they may be collected.

Java garbage collectors can handle cyclic references; they do not rely only on simple reference counting.
"""
            },
            {
                "heading": "7. Requesting Garbage Collection using System.gc()",
                "body": """
Java provides:

```java
System.gc();
```

It requests that the JVM perform garbage collection.

Important points:

- It is only a request or suggestion.
- It does not guarantee that GC will run immediately.
- It does not guarantee that a particular object will be collected.
- The JVM may ignore the request.
- Program correctness should never depend on this call.
"""
            },
            {
                "heading": "8. Runtime.gc()",
                "body": """
The Runtime class also provides a garbage collection request method.

```java
Runtime.getRuntime().gc();
```

This is another request to the JVM to perform garbage collection.

It has essentially the same non-guaranteed nature as System.gc().
"""
            },
            {
                "heading": "9. finalize() Method and Its Status",
                "body": """
Historically, Java provided the `finalize()` method inherited from Object. The garbage collector could invoke finalization before reclaiming certain objects.

However, finalization is deprecated for removal because it is unpredictable, unsafe and difficult to use correctly.

Important points:

- Do not depend on finalize() for resource cleanup.
- Its execution time is not guaranteed.
- It may never execute before program termination.
- Modern Java code should use try-with-resources and explicit resource-management techniques.

Example of a resource-management approach:

```java
try (java.io.FileReader reader =
         new java.io.FileReader("data.txt")) {
    System.out.println(reader.read());
}
```

The resource is closed automatically when the try block exits.
"""
            },
            {
                "heading": "10. Garbage Collection Algorithms",
                "body": """
Garbage collectors use different strategies to identify and reclaim unused objects.

Common conceptual approaches include:

**A. Mark and Sweep**

1. Identify reachable objects by marking them.
2. Reclaim unmarked objects.

**B. Mark and Compact**

1. Mark reachable objects.
2. Move or compact live objects to reduce fragmentation.
3. Reclaim unused space.

**C. Copying Collection**

1. Copy live objects from one memory region to another.
2. Reclaim the original region.

Modern JVM garbage collectors may combine multiple techniques.
"""
            },
            {
                "heading": "11. Generational Garbage Collection",
                "body": """
Many JVM garbage collectors use the generational hypothesis: many objects become unreachable relatively soon after creation.

Heap memory may be managed using generations such as:

- Young generation: Often contains newly created objects.
- Old generation: Often contains objects that have survived multiple collection cycles.

Young-generation collections are often called minor collections in traditional GC terminology. Collections involving old-generation memory may be called major or full collections, depending on the collector and context.

Exact generations and collection behaviour vary between garbage collectors.
"""
            },
            {
                "heading": "12. Memory Leak in Java",
                "body": """
A memory leak can occur when an application retains references to objects that it no longer needs.

Even though Java has automatic garbage collection, reachable but unnecessary objects cannot be reclaimed.

Common causes:

- Unused objects retained in static collections.
- Collections that keep growing without removing entries.
- Listeners or callbacks that are never unregistered.
- Unclosed resources.
- Unnecessary long-lived references.

Garbage collection cannot automatically identify whether an application logically needs an object. It primarily works with reachability.
"""
            },
            {
                "heading": "13. Garbage Collection vs Manual Memory Management",
                "body": """
| Garbage Collection | Manual Memory Management |
|---|---|
| JVM manages heap reclamation | Programmer explicitly releases allocated memory |
| Reduces manual deallocation errors | Requires careful deallocation |
| Collection timing is not deterministic | Release operations are controlled by code |
| Uses runtime resources | Requires programmer-managed cleanup |
| Does not automatically close every external resource | External resources still require explicit cleanup |
"""
            },
            {
                "heading": "14. Can We Force Garbage Collection?",
                "body": """
No. Java does not provide a normal application-level method that guarantees immediate garbage collection.

System.gc() and Runtime.getRuntime().gc() are requests.

The JVM decides whether and when to perform collection.

Therefore, the following statement is incorrect:

"Calling System.gc() always destroys all unused objects immediately."

The correct statement is:

"System.gc() requests garbage collection, but execution is not guaranteed."
"""
            },
            {
                "heading": "15. Important Exam Differences",
                "body": """
**Eligible vs Collected**

- Eligible: An object is no longer reachable and can be collected.
- Collected: The garbage collector has actually reclaimed its memory.

**Null vs Garbage Collection**

Assigning null removes one reference. It does not itself perform garbage collection.

**Reachability vs Reference Count**

Java's garbage collectors can identify unreachable cycles. An object does not remain alive merely because another unreachable object refers to it.

**Heap vs Stack**

GC primarily reclaims heap objects. Method execution frames are managed separately by the JVM.
"""
            },
            {
                "heading": "16. Best Practices",
                "body": """
- Avoid retaining unnecessary object references.
- Remove unused entries from long-lived collections.
- Close files, streams and database connections properly.
- Prefer try-with-resources for AutoCloseable resources.
- Do not depend on System.gc().
- Do not use finalize() for cleanup.
- Use profiling tools to investigate memory problems.
- Avoid creating unnecessary objects in performance-sensitive code.
"""
            },
            {
                "heading": "17. Common MCQ Facts",
                "body": """
1. Garbage collection is managed by the JVM.
2. It primarily reclaims unreachable heap objects.
3. System.gc() is a request, not a guarantee.
4. Objects can become eligible when references are removed.
5. Circular references do not prevent collection if the group is unreachable.
6. Java uses reachability analysis rather than relying only on reference counting.
7. An eligible object may not be collected immediately.
8. finalize() is deprecated for removal.
9. GC does not automatically close external resources.
10. Memory leaks can still occur in Java.
"""
            }
        ],
        "code": """class Student {
    int rollNumber;

    Student(int rollNumber) {
        this.rollNumber = rollNumber;
        System.out.println("Object created: " + rollNumber);
    }
}

public class Main {
    public static void main(String[] args) {
        Student s1 = new Student(101);
        Student s2 = new Student(102);

        s1 = null;

        System.out.println("First reference removed");

        s2 = null;

        System.out.println("Both references removed");

        System.gc();

        System.out.println("GC request sent");
    }
}""",
        "output": """Object created: 101
Object created: 102
First reference removed
Both references removed
GC request sent""",
        "diagram": """digraph GarbageCollection {
    graph [rankdir=TB, bgcolor="transparent"];
    node [shape=box, style="rounded,filled", fillcolor="#263449", fontcolor="white", color="#7C9CCB"];
    edge [color="#9CA3AF"];

    A [label="Object Created in Heap"];
    B [label="Reachable from GC Root?"];
    C [label="Yes: Object remains reachable"];
    D [label="No: Object becomes eligible"];
    E [label="Garbage Collector may reclaim memory"];

    A -> B;
    B -> C [label=" Yes "];
    B -> D [label=" No "];
    D -> E;
}""",
        "related": [
            ("Objects in Java", "objects"),
            ("Classes in Java", "classes"),
            ("Static Members", "static_members"),
            ("Constructors", "constructors")
        ],
        "exam_points": [
            "Garbage collection is managed by the JVM.",
            "It reclaims memory occupied by unreachable heap objects.",
            "An object becomes eligible when no live reference path reaches it.",
            "Assigning null does not immediately collect an object.",
            "Multiple references can point to the same object.",
            "Unreachable circular references can be collected.",
            "System.gc() only requests garbage collection.",
            "Runtime.getRuntime().gc() also requests garbage collection.",
            "The timing of garbage collection is not guaranteed.",
            "finalize() is deprecated for removal.",
            "Try-with-resources is preferred for closing resources.",
            "Java applications can still have memory leaks.",
            "Garbage collection does not automatically close files or database connections."
        ]
    }
}
