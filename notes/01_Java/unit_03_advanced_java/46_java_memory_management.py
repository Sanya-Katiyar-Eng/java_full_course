
NOTES = {
    "java_memory_management": {
        "title": "Java Memory Management",
        "content": [
            {
                "heading": "1. Introduction",
                "text": """
Java Memory Management is the process of allocating, using and reclaiming memory during program execution.

The JVM manages runtime memory areas and automatically reclaims eligible heap objects through garbage collection.
"""
            },
            {
                "heading": "2. Stack Memory",
                "text": """
Each Java thread has its own JVM stack.

A stack contains frames created for method invocations.

A frame generally stores:
- Local variables.
- Operand stack.
- Runtime information needed for method execution.

A frame is removed when its method invocation completes.

Deep or infinite recursion can cause StackOverflowError.
"""
            },
            {
                "heading": "3. Heap Memory",
                "text": """
Heap memory is shared among Java threads.

It stores:
- Objects.
- Arrays.
- Instance data.

Heap memory is managed by garbage collection.

If the JVM cannot allocate more heap memory, it may throw OutOfMemoryError.
"""
            },
            {
                "heading": "4. Stack vs Heap",
                "text": """
Stack:
- Private to each thread.
- Stores method frames.
- Supports method execution.
- Frames are removed as methods return.

Heap:
- Shared among threads.
- Stores objects and arrays.
- Managed by garbage collection.
"""
            },
            {
                "heading": "5. Escape Analysis",
                "text": """
Escape analysis is an optimization technique used by JVM implementations.

The JVM analyzes whether an object can be accessed outside a particular scope or thread.

Based on the analysis, the JVM may optimize object allocation and synchronization.

Important:
Escape analysis does not guarantee that an object will always be allocated on the stack.
"""
            },
            {
                "heading": "6. StackOverflowError",
                "text": """
StackOverflowError occurs when a thread's stack cannot accommodate additional method frames.

Common cause:
- Deep recursion.
- Infinite recursive calls.

Example:

public class Main {
    static void call() {
        call();
    }

    public static void main(String[] args) {
        call();
    }
}

The method keeps calling itself without a stopping condition.
"""
            },
            {
                "heading": "7. OutOfMemoryError",
                "text": """
OutOfMemoryError occurs when the JVM cannot allocate the requested memory.

Possible causes:
- Heap memory exhaustion.
- Excessive object creation.
- Memory leaks.
- Metaspace exhaustion.
- Native memory limitations.

The exact cause depends on the memory area involved.
"""
            },
            {
                "heading": "8. Important Exam Points",
                "text": """
- Every thread has its own Java stack.
- Heap is shared among threads.
- Objects and arrays are stored in heap memory.
- Method calls create stack frames.
- StackOverflowError is commonly related to excessive recursion.
- OutOfMemoryError indicates memory allocation failure.
- Escape analysis is a JVM optimization technique.
"""
            }
        ],
        "related": (
            ("JVM Architecture", "jvm_architecture"),
            ("Garbage Collection", "garbage_collection"),
            ("Garbage Collection Algorithms", "garbage_collection_algorithms"),
            ("Java Memory Leaks", "java_memory_leaks"),
            ("Multithreading", "multithreading")
        )
    }
}
