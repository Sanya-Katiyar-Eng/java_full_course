
NOTES = {
    "byte_streams": {
        "title": "Byte Streams in Java",
        "content": """
## Byte Streams in Java

Byte streams are used to read and write data in the form of bytes.

They are mainly used for binary files such as images, audio,
videos and other binary data.

### Main Classes

1. FileInputStream – reads bytes from a file.
2. FileOutputStream – writes bytes into a file.

### FileInputStream Example

```java
import java.io.FileInputStream;

public class Main {
    public static void main(String[] args) {
        try {
            FileInputStream fin =
                new FileInputStream("input.txt");

            int data;

            while ((data = fin.read()) != -1) {
                System.out.print((char) data);
            }

            fin.close();
        } catch (Exception e) {
            System.out.println(e);
        }
    }
}
```

### FileOutputStream Example

```java
import java.io.FileOutputStream;

public class Main {
    public static void main(String[] args) {
        try {
            FileOutputStream fout =
                new FileOutputStream("output.txt");

            String message = "Hello Java";

            fout.write(message.getBytes());

            fout.close();

            System.out.println("Data written");
        } catch (Exception e) {
            System.out.println(e);
        }
    }
}
```

### Important Methods

| Method | Purpose |
|---|---|
| read() | Reads a byte |
| write() | Writes byte data |
| close() | Closes the stream |
| available() | Returns estimated readable bytes |

### Important Points

- FileInputStream is used for input.
- FileOutputStream is used for output.
- read() returns -1 when the end of the file is reached.
- Byte streams handle 8-bit bytes.
- These classes belong to java.io.
"""
    }
}
