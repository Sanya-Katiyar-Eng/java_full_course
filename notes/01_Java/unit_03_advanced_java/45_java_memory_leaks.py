
NOTES = {
    "java_memory_leaks": {
        "title": "Memory Leaks in Java",
        "content": [
            {
                "heading": "1. Introduction",
                "text": """
A memory leak occurs when an application unnecessarily retains references to objects that are no longer needed.

Java has automatic garbage collection, but memory leaks are still possible.

The garbage collector cannot reclaim an object while it remains reachable.
"""
            },
            {
                "heading": "2. Common Causes",
                "text": """
1. Unused objects retained in static collections.
2. Listeners or callbacks not removed.
3. Unnecessary references maintained by long-lived objects.
4. Improper cache management.
5. Resources not closed properly.
6. ThreadLocal values retained in thread pools.
"""
            },
            {
                "heading": "3. Example of a Memory Leak",
                "text": """
import java.util.ArrayList;
import java.util.List;

public class MemoryLeakExample {

    static List<byte[]> data = new ArrayList<>();

    public static void main(String[] args) {

        while (true) {
            data.add(new byte[1024 * 1024]);
        }
    }
}

Explanation:
The static list continuously retains references to allocated arrays.

These arrays remain reachable, so garbage collection cannot reclaim them.

The program may eventually throw OutOfMemoryError.
"""
            },
            {
                "heading": "4. How to Prevent Memory Leaks",
                "text": """
- Remove unused objects from collections.
- Avoid unnecessary static references.
- Unregister listeners when they are no longer required.
- Use caches with suitable eviction policies.
- Remove ThreadLocal values when finished.
- Close files, database connections and streams.
- Review object references carefully.
"""
            },
            {
                "heading": "5. Memory Leak vs Memory Overflow",
                "text": """
Memory Leak:
Unnecessary references keep objects reachable, causing memory usage to grow.

OutOfMemoryError:
The JVM cannot allocate the required memory.

A memory leak can contribute to OutOfMemoryError, but not every OutOfMemoryError is caused by a memory leak.
"""
            },
            {
                "heading": "6. Detecting Memory Leaks",
                "text": """
Useful tools include:

Java Flight Recorder (JFR):
Records runtime information for performance analysis.

Java Mission Control (JMC):
Helps inspect Java Flight Recorder recordings.

VisualVM:
Can monitor memory and inspect heap dumps.

Heap Dump:
A snapshot of objects and their references in memory.

MAT (Memory Analyzer Tool):
Helps analyze heap dumps and identify retained objects.
"""
            },
            {
                "heading": "7. Important Exam Points",
                "text": """
- Java can still have memory leaks despite automatic GC.
- Reachable unused objects cannot be collected.
- Static collections can retain objects unnecessarily.
- OutOfMemoryError indicates an allocation failure.
- Heap dumps help investigate memory problems.
"""
            }
        ],
        "related": (
            ("Garbage Collection", "garbage_collection"),
            ("Garbage Collection Algorithms", "garbage_collection_algorithms"),
            ("ThreadLocal", "thread_local"),
            ("JVM Architecture", "jvm_architecture")
        )
    }
}
