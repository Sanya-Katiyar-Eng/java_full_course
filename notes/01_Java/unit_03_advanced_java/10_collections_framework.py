
NOTES = {
    "collections_framework": {
        "title": "Java Collections Framework",
        "unit": "Unit III - Advanced Java",
        "sections": [
            {
                "heading": "1. Introduction",
                "body": '''
The Java Collections Framework (JCF) is a set of interfaces, classes and algorithms used to store and manipulate groups of objects.

It provides ready-made data structures such as lists, sets, queues and maps.

**Advantages:**
- Dynamic storage.
- Reusable data structures.
- Built-in searching and sorting methods.
- Standardized interfaces.
- Reduced programming effort.
'''
            },
            {
                "heading": "2. Collection Hierarchy",
                "body": '''
The main Collection interface hierarchy is:

```text id="gpx7yx"
                  Iterable
                     |
                 Collection
                /     |      \\
              List   Set    Queue
               |      |        |
          ArrayList  HashSet  PriorityQueue
          LinkedList TreeSet  ArrayDeque
          Vector
            |
          Stack
```

**Map is separate from Collection:**

```text id="a5k3by"
                  Map
                   |
          +--------+--------+
          |        |        |
       HashMap  TreeMap  LinkedHashMap
```

**Important:** Map does not extend Collection.
'''
            },
            {
                "heading": "3. List Interface",
                "body": '''
List is an ordered collection that allows duplicate elements.

Important implementations:

**ArrayList**
- Uses a resizable array.
- Fast random access.
- Insertion or deletion in the middle may require shifting elements.

**LinkedList**
- Uses a doubly linked list.
- Efficient insertion and deletion when the position/node is already known.
- Random access is slower than ArrayList.

**Vector**
- A legacy synchronized resizable array.
- Generally slower than ArrayList for ordinary single-threaded use.

**Stack**
- Legacy LIFO data structure.
- Extends Vector.
- Modern code often prefers Deque for stack operations.
'''
            },
            {
                "heading": "4. Set Interface",
                "body": '''
Set is a collection that does not allow duplicate elements.

Important implementations:

**HashSet**
- Uses hashing.
- Does not guarantee iteration order.
- Allows one null element.

**LinkedHashSet**
- Maintains insertion order.
- Does not allow duplicates.

**TreeSet**
- Stores elements in sorted order according to natural ordering or a Comparator.
- Does not allow null elements with natural ordering in standard modern implementations.
- Generally provides logarithmic basic operations.
'''
            },
            {
                "heading": "5. Queue Interface",
                "body": '''
Queue is generally used to process elements in FIFO order.

Important implementations:

**PriorityQueue**
- Orders elements according to priority.
- Head is the least element by default under natural ordering.
- Does not guarantee sorted iteration.

**ArrayDeque**
- Resizable array-based double-ended queue.
- Supports insertion and removal at both ends.
- Does not allow null elements.
- Can be used as a queue or stack.
'''
            },
            {
                "heading": "6. Map Interface",
                "body": '''
Map stores data as key-value pairs.

Each key must be unique, but values may be duplicated.

Important implementations:

**HashMap**
- Stores key-value pairs using hashing.
- Does not guarantee order.
- Allows one null key and multiple null values.

**LinkedHashMap**
- Maintains insertion order by default.
- Can also be configured for access order.

**TreeMap**
- Stores keys in sorted order.
- Uses natural ordering or a Comparator.
- Does not permit null keys with natural ordering.
'''
            },
            {
                "heading": "7. Important Collection Methods",
                "body": '''
| Method | Purpose |
|---|---|
| add() | Adds an element |
| remove() | Removes an element |
| contains() | Checks whether element exists |
| size() | Returns number of elements |
| isEmpty() | Checks whether collection is empty |
| clear() | Removes all elements |
| iterator() | Returns an iterator |
| addAll() | Adds elements from another collection |
| removeAll() | Removes matching elements |
| retainAll() | Keeps only common elements |

**Important:** These methods are declared by different collection interfaces or inherited from their parent interfaces.
'''
            },
            {
                "heading": "8. Iterator and ListIterator",
                "body": '''
**Iterator**
- Traverses a collection in the forward direction.
- Provides `hasNext()`, `next()` and optional `remove()`.

**ListIterator**
- Works only with List implementations.
- Supports forward and backward traversal.
- Provides `hasPrevious()`, `previous()`, `add()` and `set()`.

**Difference:** ListIterator supports bidirectional traversal; Iterator does not.
'''
            },
            {
                "heading": "9. Comparable and Comparator",
                "body": '''
**Comparable**
- Defines natural ordering.
- Implemented by the class whose objects are compared.
- Uses `compareTo()`.

**Comparator**
- Defines an external or custom ordering.
- Uses `compare()`.
- Allows multiple sorting strategies.

**Exam point:** Comparable belongs to `java.lang`; Comparator belongs to `java.util`.
'''
            },
            {
                "heading": "10. Collections Utility Class",
                "body": '''
`Collections` is a utility class in `java.util` that provides static methods for working with collections.

Important methods:
- `Collections.sort(list)`
- `Collections.reverse(list)`
- `Collections.shuffle(list)`
- `Collections.max(collection)`
- `Collections.min(collection)`
- `Collections.frequency(collection, element)`
- `Collections.binarySearch(list, key)`

**Remember:** Collection is an interface, whereas Collections is a utility class.
'''
            }
        ],
        "code": '''import java.util.*;

public class Main {

    public static void main(String[] args) {

        List<Integer> numbers = new ArrayList<>();

        numbers.add(30);
        numbers.add(10);
        numbers.add(20);
        numbers.add(10);

        System.out.println("List: " + numbers);

        Collections.sort(numbers);

        System.out.println("Sorted: " + numbers);

        Set<Integer> unique = new HashSet<>(numbers);

        System.out.println("Set: " + unique);

        Map<Integer, String> students = new HashMap<>();

        students.put(1, "Aman");
        students.put(2, "Riya");

        System.out.println(students);
    }
}''',
        "output": '''List: [30, 10, 20, 10]
Sorted: [10, 10, 20, 30]
Set: [10, 20, 30]
{1=Aman, 2=Riya}

Note: HashSet and HashMap iteration order is not guaranteed.''',
        "related": [
            ("Interfaces in Java", "interfaces"),
            ("Multithreading", "multithreading"),
            ("Arrays in Java", "arrays_intro")
        ],
        "exam_points": [
            "Collection is the root interface of the main collection hierarchy.",
            "Map does not extend Collection.",
            "List allows duplicates and maintains positional order.",
            "Set does not allow duplicates.",
            "Queue commonly follows FIFO ordering.",
            "HashSet does not guarantee iteration order.",
            "LinkedHashSet maintains insertion order.",
            "TreeSet stores elements in sorted order.",
            "ArrayList uses a resizable array.",
            "LinkedList uses a doubly linked list.",
            "HashMap stores key-value pairs.",
            "HashMap allows one null key and multiple null values.",
            "TreeMap sorts keys.",
            "Comparable uses compareTo().",
            "Comparator uses compare().",
            "Collection is an interface; Collections is a utility class.",
            "PriorityQueue iteration is not guaranteed to be sorted."
        ]
    }
}
