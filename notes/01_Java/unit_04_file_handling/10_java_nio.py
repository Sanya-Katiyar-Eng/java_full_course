
NOTES = {
    "java_nio": {
        "title": "Java NIO (New I/O)",
        "content": """
## Java NIO

NIO stands for New Input/Output.

It was introduced in Java 1.4 to provide an efficient
way of performing input and output operations.

### Main Components

1. Buffer
2. Channel
3. Selector

### Important Classes

| Class | Purpose |
|---|---|
| Path | Represents file path |
| Files | Performs file operations |
| FileChannel | Reads and writes file data |
| ByteBuffer | Stores bytes temporarily |

### Path Example

```java
import java.nio.file.Path;
import java.nio.file.Paths;

public class Main {
    public static void main(String[] args) {
        Path path = Paths.get("data.txt");

        System.out.println(path.getFileName());
    }
}
```

### Files Example

```java
import java.nio.file.Files;
import java.nio.file.Path;
import java.nio.file.Paths;
import java.io.IOException;

public class Main {
    public static void main(String[] args)
            throws IOException {

        Path path = Paths.get("data.txt");

        Files.write(path, "Hello Java".getBytes());

        String data = new String(Files.readAllBytes(path));

        System.out.println(data);
    }
}
```

### Important Points

- NIO means New Input/Output.
- Path represents a file or directory path.
- Files provides static methods for file operations.
- Buffer temporarily stores data.
- Channel transfers data between a buffer and an I/O source.
- NIO supports non-blocking I/O.
"""
    }
}
