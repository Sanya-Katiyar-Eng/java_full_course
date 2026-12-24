
NOTES = {
    "serialization_deserialization": {
        "title": "Serialization and Deserialization",
        "content": r"""
# Serialization and Deserialization

## 1. Introduction

Serialization is the process of converting an object's state into a byte stream so that it can be stored in a file or transmitted over a network.

Deserialization is the reverse process: converting the byte stream back into an object.

**Serialization:** Object → Byte Stream

**Deserialization:** Byte Stream → Object

Java provides serialization support through the `java.io` package.

## 2. Serializable Interface

- `Serializable` is a marker interface.
- It does not contain methods.
- A class must implement `Serializable` to allow its objects to be serialized using Java's default serialization mechanism.

Syntax:

```java
import java.io.Serializable;

class Student implements Serializable {
    int id;
    String name;
}
```

## 3. ObjectOutputStream

`ObjectOutputStream` writes objects to an output stream.

Important method:

- `writeObject(Object obj)` – writes an object.

Example:

```java
import java.io.*;

class Student implements Serializable {
    int id;
    String name;

    Student(int id, String name) {
        this.id = id;
        this.name = name;
    }
}

public class SerializeDemo {
    public static void main(String[] args) {
        Student s = new Student(101, "Aman");

        try (ObjectOutputStream out =
                 new ObjectOutputStream(
                     new FileOutputStream("student.dat"))) {

            out.writeObject(s);
            System.out.println("Object serialized");

        } catch (IOException e) {
            System.out.println(e.getMessage());
        }
    }
}
```

## 4. ObjectInputStream

`ObjectInputStream` reads objects from an input stream.

Important method:

- `readObject()` – reads an object and returns it as `Object`.

Example:

```java
import java.io.*;

public class DeserializeDemo {
    public static void main(String[] args) {
        try (ObjectInputStream in =
                 new ObjectInputStream(
                     new FileInputStream("student.dat"))) {

            Student s = (Student) in.readObject();

            System.out.println(s.id);
            System.out.println(s.name);

        } catch (IOException | ClassNotFoundException e) {
            System.out.println(e.getMessage());
        }
    }
}
```

The `Student` class must be available when the object is deserialized.

## 5. serialVersionUID

`serialVersionUID` is a version identifier used during serialization and deserialization.

Example:

```java
private static final long serialVersionUID = 1L;
```

If the serial version of the class does not match the version recorded in the serialized data, deserialization may fail with `InvalidClassException`.

It is good practice to declare it explicitly in serializable classes.

## 6. Serialization of Object References

If an object contains references to other objects, those referenced objects must also be serializable for the complete object graph to be serialized successfully.

Otherwise, Java may throw `NotSerializableException`.

## 7. Advantages

1. Object state can be saved for later use.
2. Objects can be transferred between systems.
3. It can support caching and session storage.
4. It simplifies object persistence in suitable applications.

## 8. Limitations and Security

- Java serialization is Java-specific.
- Changes in class structure can affect compatibility.
- Serialized data should not be accepted blindly from untrusted sources.
- Deserialization of untrusted data can create security risks.
- For long-term or cross-language data exchange, formats such as JSON are often more suitable.

## 9. Important Exam Points

- `Serializable` is a marker interface.
- It belongs to `java.io`.
- `ObjectOutputStream` is used for writing objects.
- `ObjectInputStream` is used for reading objects.
- `writeObject()` serializes an object.
- `readObject()` deserializes an object.
- `serialVersionUID` identifies a serialized class version.
- `NotSerializableException` occurs when a non-serializable object prevents serialization.
- `InvalidClassException` can occur due to serialization version incompatibility.

## 10. Quick Difference

| Serialization | Deserialization |
|---|---|
| Object to byte stream | Byte stream to object |
| Saves object state | Restores object state |
| ObjectOutputStream | ObjectInputStream |
| writeObject() | readObject() |
"""
        ,
        "related": (
            ("Exception Handling", "exception_handling"),
            ("File Handling", "file_handling"),
            ("Transient and Volatile Keywords", "transient_volatile_keywords"),
        ),
    }
}
