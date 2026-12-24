
NOTES = {
    "list_implementations": {
        "title": "List Implementations in Java",
        "sections": [
            {
                "heading": "1. Introduction to List",
                "content": """
A List is an ordered collection that allows duplicate elements.

Important characteristics:
- Maintains insertion order.
- Allows duplicate values.
- Supports index-based access.
- Can contain multiple null values in implementations that permit null.

Common List implementations:
1. ArrayList
2. LinkedList
3. Vector
4. Stack
"""
            },
            {
                "heading": "2. ArrayList",
                "content": """
ArrayList is a resizable-array implementation of the List interface.

Features:
- Maintains insertion order.
- Allows duplicates and null values.
- Provides fast random access.
- Insertion or deletion in the middle may require shifting elements.
- It is not synchronized by default.

Example:

```java
import java.util.*;

class Main {
    public static void main(String[] args) {
        ArrayList<String> names = new ArrayList<>();

        names.add("Aman");
        names.add("Riya");
        names.add("Aman");

        System.out.println(names);
        System.out.println(names.get(1));

        names.set(1, "Sanya");
        names.remove("Aman");

        System.out.println(names);
    }
}
```

Common methods:
- add(element)
- add(index, element)
- get(index)
- set(index, element)
- remove(index)
- remove(object)
- contains(element)
- size()
- isEmpty()
- clear()
"""
            },
            {
                "heading": "3. LinkedList",
                "content": """
LinkedList is implemented as a doubly linked list in Java.

Each node stores:
- Previous node reference
- Data
- Next node reference

Features:
- Maintains insertion order.
- Allows duplicates and null values.
- Implements both List and Deque.
- Does not provide fast index-based access.
- Insertion and deletion at known positions can be efficient.

Example:

```java
import java.util.*;

class Main {
    public static void main(String[] args) {
        LinkedList<Integer> numbers = new LinkedList<>();

        numbers.add(10);
        numbers.add(20);
        numbers.addFirst(5);
        numbers.addLast(30);

        System.out.println(numbers);

        numbers.removeFirst();
        numbers.removeLast();

        System.out.println(numbers);
    }
}
```

Important methods:
- addFirst()
- addLast()
- getFirst()
- getLast()
- removeFirst()
- removeLast()
"""
            },
            {
                "heading": "4. Vector",
                "content": """
Vector is a growable-array implementation of List.

Features:
- Maintains insertion order.
- Allows duplicates and null values.
- Methods are synchronized.
- It is a legacy collection class.
- Usually has more synchronization overhead than ArrayList.

Example:

```java
import java.util.*;

class Main {
    public static void main(String[] args) {
        Vector<Integer> v = new Vector<>();

        v.add(10);
        v.add(20);
        v.add(30);

        System.out.println(v);
        System.out.println(v.capacity());
    }
}
```

Important methods:
- capacity()
- size()
- addElement()
- elementAt()
- removeElement()
"""
            },
            {
                "heading": "5. Stack",
                "content": """
Stack is a legacy class that extends Vector and follows LIFO
(Last In, First Out).

Main operations:
- push(): inserts an element.
- pop(): removes and returns the top element.
- peek(): returns the top element without removing it.
- empty(): checks whether the stack is empty.
- search(): searches for an element.

Example:

```java
import java.util.*;

class Main {
    public static void main(String[] args) {
        Stack<Integer> stack = new Stack<>();

        stack.push(10);
        stack.push(20);
        stack.push(30);

        System.out.println(stack.peek());
        System.out.println(stack.pop());
        System.out.println(stack);
    }
}
```

For modern stack-like operations, ArrayDeque is generally preferred.
"""
            },
            {
                "heading": "6. ArrayList vs LinkedList",
                "content": """
ArrayList:
- Backed by a dynamic array.
- Fast index-based access.
- Middle insertion/deletion may require shifting.

LinkedList:
- Backed by a doubly linked list.
- Sequential access.
- No shifting of elements during node insertion/deletion.
- Requires extra memory for node references.

Important complexity comparison (general case):

Operation              ArrayList       LinkedList
Index access            O(1)            O(n)
Search by value         O(n)            O(n)
Append at end           Amortized O(1)  O(1)
Insert at beginning     O(n)            O(1)
Remove first            O(n)            O(1)

Note: LinkedList insertion/removal at an arbitrary index also
requires traversal, so it is not automatically O(1).
"""
            },
            {
                "heading": "7. Important Exam Points",
                "content": """
- ArrayList uses a resizable array.
- LinkedList uses a doubly linked list.
- Vector is synchronized.
- Stack extends Vector.
- ArrayList and LinkedList are not synchronized by default.
- List allows duplicate elements.
- List supports index-based operations.
- ArrayDeque is generally preferred over legacy Stack.
"""
            }
        ],
        "related": [
            ("Collections Framework", "collections_framework"),
            ("Arrays", "arrays_intro"),
            ("Generics", "generics")
        ]
    }
}
