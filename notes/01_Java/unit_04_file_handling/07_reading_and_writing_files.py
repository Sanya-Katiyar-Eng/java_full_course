
NOTES = {
    "reading_and_writing_files": {
        "title": "Reading and Writing Files",
        "content": """
## Reading and Writing Files in Java

File reading means retrieving data from a file.
File writing means storing data into a file.

### Reading a File

Java provides FileReader and BufferedReader to read text files.

```java
import java.io.*;

public class Main {
    public static void main(String[] args) throws IOException {
        BufferedReader br =
            new BufferedReader(new FileReader("data.txt"));

        String line;

        while ((line = br.readLine()) != null) {
            System.out.println(line);
        }

        br.close();
    }
}
```

### Writing a File

Java provides FileWriter and BufferedWriter to write text files.

```java
import java.io.*;

public class Main {
    public static void main(String[] args) throws IOException {
        BufferedWriter bw =
            new BufferedWriter(new FileWriter("data.txt"));

        bw.write("Welcome to Java File Handling");

        bw.close();
    }
}
```

### Difference

| Reading | Writing |
|---|---|
| Retrieves data | Stores data |
| Input operation | Output operation |
| FileReader | FileWriter |
| BufferedReader | BufferedWriter |

### Important Points

- readLine() reads one complete line.
- write() writes data into a file.
- Reading does not normally modify file content.
- FileWriter in default mode overwrites existing content.
"""
    }
}
