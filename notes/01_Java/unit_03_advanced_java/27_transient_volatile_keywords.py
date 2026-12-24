
NOTES = {
    "transient_volatile_keywords": {
        "title": "Transient and Volatile Keywords",
        "content": r"""
# Transient and Volatile Keywords

Java provides `transient` and `volatile` as field modifiers. They solve different problems.

- `transient` is mainly related to serialization.
- `volatile` is related to visibility of shared variables between threads.

## 1. transient Keyword

The `transient` keyword tells Java's default serialization mechanism to skip a particular instance variable.

Syntax:

```java
transient dataType variableName;
```

Example:

```java
import java.io.*;

class User implements Serializable {
    private static final long serialVersionUID = 1L;

    String username;
    transient String password;

    User(String username, String password) {
        this.username = username;
        this.password = password;
    }
}
```

When a `User` object is serialized using default Java serialization:

- `username` is serialized.
- `password` is skipped because it is transient.

After normal deserialization, the transient field receives its default value.

Examples of default values:

| Data type | Default value |
|---|---|
| int | 0 |
| boolean | false |
| double | 0.0 |
| Object reference | null |

## 2. transient Example

```java
import java.io.*;

class Account implements Serializable {
    private static final long serialVersionUID = 1L;

    String username;
    transient String password;

    Account(String username, String password) {
        this.username = username;
        this.password = password;
    }
}

public class TransientDemo {
    public static void main(String[] args) {
        Account a = new Account("sanya", "secret123");

        try {
            ObjectOutputStream out =
                new ObjectOutputStream(
                    new FileOutputStream("account.dat"));

            out.writeObject(a);
            out.close();

            ObjectInputStream in =
                new ObjectInputStream(
                    new FileInputStream("account.dat"));

            Account restored = (Account) in.readObject();
            in.close();

            System.out.println(restored.username);
            System.out.println(restored.password);

        } catch (IOException | ClassNotFoundException e) {
            System.out.println(e.getMessage());
        }
    }
}
```

Expected output:

```text
sanya
null
```

The password was skipped during default serialization.

**Important:** `transient` does not encrypt or securely erase a field. It only excludes the field from default serialization.

## 3. volatile Keyword

The `volatile` keyword is used with variables shared between threads.

It ensures that reads and writes of that variable follow Java's memory visibility rules.

Syntax:

```java
volatile dataType variableName;
```

Example:

```java
class SharedData {
    volatile boolean running = true;
}

public class VolatileDemo {
    public static void main(String[] args)
            throws InterruptedException {

        SharedData data = new SharedData();

        Thread worker = new Thread(() -> {
            while (data.running) {
                // Work continues while running is true.
            }

            System.out.println("Worker stopped");
        });

        worker.start();

        Thread.sleep(1000);

        data.running = false;
    }
}
```

The worker thread reads the shared `running` variable. Declaring it volatile ensures that updates made by another thread become visible according to Java's memory model.

## 4. What volatile Does Not Guarantee

`volatile` does not make compound operations atomic.

Example:

```java
volatile int count = 0;

count++;
```

`count++` involves multiple steps:

1. Read the current value.
2. Add one.
3. Write the new value.

Two threads can interfere with these steps. Therefore, `volatile` alone does not make `count++` thread-safe.

For atomic updates, use:

- `synchronized`
- `AtomicInteger`
- Other suitable concurrency utilities.

## 5. Difference Between transient and volatile

| transient | volatile |
|---|---|
| Related to serialization | Related to concurrency |
| Excludes a field from default serialization | Provides visibility guarantees between threads |
| Used with instance fields | Used with shared fields |
| Does not provide thread safety | Does not make compound operations atomic |
| Deserialized field gets its default value under default serialization | Does not change a variable's default value |

## 6. Important Exam Points

- `transient` prevents a field from being serialized by default Java serialization.
- `volatile` establishes visibility and ordering guarantees for access to a shared variable.
- A transient `int` normally becomes `0` after default deserialization.
- A transient object reference normally becomes `null`.
- `volatile` does not guarantee atomicity of `count++`.
- `transient` and `volatile` are not interchangeable.
- Static fields are not part of an object's default serialized state.
"""
        ,
        "related": (
            ("Serialization and Deserialization", "serialization_deserialization"),
            ("Multithreading", "multithreading"),
            ("Synchronization", "synchronization"),
            ("Race Conditions and Deadlock", "race_conditions_deadlock"),
        ),
    }
}
