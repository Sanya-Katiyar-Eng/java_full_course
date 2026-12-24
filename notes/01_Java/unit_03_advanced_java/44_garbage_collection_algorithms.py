
NOTES = {
    "garbage_collection_algorithms": {
        "title": "Garbage Collection Algorithms",
        "content": [
            {
                "heading": "1. Introduction",
                "text": """
Garbage Collection (GC) is the automatic process of reclaiming heap memory occupied by objects that are no longer reachable.

The programmer does not normally need to manually free Java objects.

The JVM decides when garbage collection should run.
"""
            },
            {
                "heading": "2. Object Reachability",
                "text": """
An object is eligible for garbage collection when it is no longer reachable from any GC root.

Common GC roots include:
- References from active thread stacks.
- Static references.
- References held by JNI.
- Other JVM-internal references.

An object can be unreachable even when it participates in a circular reference with other objects.
"""
            },
            {
                "heading": "3. Mark and Sweep Algorithm",
                "text": """
Mark and Sweep works in two main phases.

Mark:
The garbage collector identifies reachable objects and marks them.

Sweep:
Memory occupied by unmarked objects is reclaimed.

Advantages:
- Conceptually simple.
- Can reclaim unreachable objects.

Disadvantages:
- May create memory fragmentation.
- Can involve pauses while collection is performed.
"""
            },
            {
                "heading": "4. Mark and Compact Algorithm",
                "text": """
Mark and Compact performs three general steps:

1. Mark reachable objects.
2. Identify unreachable objects.
3. Move surviving objects together to reduce fragmentation.

Advantages:
- Reduces fragmentation.
- Creates larger contiguous free-memory regions.

Disadvantage:
- Moving objects requires additional work and reference updates.
"""
            },
            {
                "heading": "5. Copying Algorithm",
                "text": """
The copying algorithm divides memory into two regions.

One region contains active objects.
The other region is used as the destination.

Reachable objects are copied into the destination region. The roles of the regions can then be exchanged.

Advantages:
- Fast allocation in the destination region.
- Reduces fragmentation.

Disadvantage:
- Requires additional space for copying.
"""
            },
            {
                "heading": "6. Generational Garbage Collection",
                "text": """
Generational GC is based on the observation that many objects become unreachable shortly after creation.

Heap is commonly organized into:

Young Generation:
Contains newly created objects.

Old Generation:
Contains objects that survive long enough to be promoted.

Young Generation collection is commonly called Minor GC.

Old Generation collection is commonly associated with Major or Old GC terminology, although exact terminology varies by collector and JVM.
"""
            },
            {
                "heading": "7. Important Garbage Collectors",
                "text": """
Serial GC:
Uses a single thread for garbage collection.

Parallel GC:
Uses multiple threads for collection work.

G1 GC:
Divides the heap into regions and aims to meet pause-time goals.

ZGC:
Designed for very low pause times and large heaps.

Shenandoah:
Designed to reduce pause times by performing much of its work concurrently.

Availability and behavior depend on the JVM implementation and version.
"""
            },
            {
                "heading": "8. Important Exam Points",
                "text": """
- GC reclaims memory from unreachable objects.
- Mark identifies reachable objects.
- Sweep reclaims unmarked objects.
- Compact reduces fragmentation by moving objects.
- Copying moves live objects to another memory region.
- Young Generation stores newly created objects.
- Old Generation stores longer-lived objects.
- GC timing is controlled by JVM.
"""
            }
        ],
        "related": (
            ("JVM Architecture", "jvm_architecture"),
            ("Garbage Collection", "garbage_collection"),
            ("Memory Management", "memory_management")
        )
    }
}
