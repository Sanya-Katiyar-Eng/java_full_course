
NOTES = {
    "random_access_file": {
        "title": "RandomAccessFile in Java",
        "content": """
## RandomAccessFile in Java

RandomAccessFile allows reading and writing data at any position
inside a file.

Unlike sequential file access, it does not require reading the
file from beginning to end.

### Package

java.io

### Syntax

```java
RandomAccessFile file =
    new RandomAccessFile("data.txt", "rw");
```

### Common Modes

| Mode | Meaning |
|---|---|
| r | Read-only |
| rw | Read and write |
| rws | Read/write with synchronous content updates |
| rwd | Read/write with synchronous content updates to file data |

### Important Methods

| Method | Purpose |
|---|---|
| read() | Reads data |
| write() | Writes data |
| seek() | Moves file pointer |
| getFilePointer() | Returns current pointer position |
| length() | Returns file length |
| close() | Closes the file |

### Example

```java
import java.io.RandomAccessFile;

public class Main {
    public static void main(String[] args) {
        try {
            RandomAccessFile file =
                new RandomAccessFile("data.txt", "rw");

            file.writeUTF("Hello Java");

            file.seek(0);

            System.out.println(file.readUTF());

            file.close();
        } catch (Exception e) {
            System.out.println(e);
        }
    }
}
```

### Important Points

- RandomAccessFile supports both reading and writing.
- seek() changes the file pointer position.
- It supports direct access to file data.
- Useful when specific file positions need to be accessed.
"""
    }
}
