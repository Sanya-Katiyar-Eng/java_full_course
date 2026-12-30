
NOTES = {
    "file_class": {
        "title": "File Class in Java",
        "content": """
## File Class in Java

The File class represents the path of a file or directory.

It is available in the `java.io` package.

### Syntax

```java
File obj = new File("example.txt");
```

### Example

```java
import java.io.File;

public class Main {
    public static void main(String[] args) {
        try {
            File file = new File("example.txt");

            if (file.createNewFile()) {
                System.out.println("File created");
            } else {
                System.out.println("File already exists");
            }
        } catch (Exception e) {
            System.out.println(e);
        }
    }
}
```

### Important Methods

| Method | Purpose |
|---|---|
| createNewFile() | Creates a new file |
| exists() | Checks whether file exists |
| getName() | Returns file name |
| getPath() | Returns file path |
| length() | Returns file size in bytes |
| delete() | Deletes a file |
| canRead() | Checks read permission |
| canWrite() | Checks write permission |
| isDirectory() | Checks whether it is a directory |

### Important Points

- File class does not directly read or write file contents.
- It is used to manage file and directory information.
- Package: `java.io`
"""
    }
}
