
UNITS = [
    {
        "id": "unit1",
        "title": "Unit I — Java Fundamentals",
        "description": "Introduction, architecture, environment and core programming concepts.",
        "topics": [
            ("java_intro", "Introduction to Java", True),
            ("java_history", "History and Features of Java", True),
            ("jdk", "Java Development Kit (JDK)", True),
            ("jre", "Java Runtime Environment (JRE)", True),
            ("jvm", "Java Virtual Machine (JVM)", True),
            ("bytecode", "Java Bytecode", True),
            ("java_environment", "Java Environment and Installation", False),
            ("first_program", "Structure of First Java Program", False),
            ("data_types", "Data Types", False),
            ("variables", "Variables, Constants and Literals", False),
            ("type_conversion", "Type Conversion and Casting", False),
            ("operators", "Operators and Precedence", False),
            ("decision", "Decision Making Statements", False),
            ("loops", "Loops in Java", False),
            ("jump", "Jump Statements", False),
            ("scope", "Variable Scope", False)
        ]
    }
]


NOTES = {

    "java_intro": {
        "title": "Introduction to Java",
        "unit": "Unit I — Java Fundamentals",
        "sections": [
            {
                "heading": "1. What is Java?",
                "body": """
Java is a **high-level, general-purpose, class-based and
object-oriented programming language**.

It was designed to make application development easier,
more secure and portable across different platforms.

Java source code is compiled into **Bytecode**. This
bytecode is executed by the **JVM (Java Virtual Machine)**.

This is the main reason Java is known for platform
independence.

**Simple meaning:** Java is a programming language used
to develop desktop applications, web applications,
enterprise software and many other types of systems.
"""
            },
            {
                "heading": "2. Why is Java called platform independent?",
                "body": """
Normally, programs compiled for one operating system may
not run directly on another operating system.

Java follows a different approach:

1. The programmer writes Java source code.
2. The Java compiler converts it into bytecode.
3. The JVM available on a system executes that bytecode.

Therefore, the same Java bytecode can run on different
operating systems if a compatible JVM is available.

This concept is commonly expressed as:

**Write Once, Run Anywhere (WORA).**
"""
            },
            {
                "heading": "3. Important characteristics of Java",
                "body": """
- **Simple:** Java avoids many complex features of older languages.
- **Object-oriented:** Programs can be organized using classes and objects.
- **Platform independent:** Java bytecode can run on compatible JVMs.
- **Secure:** Java provides runtime checks and memory safety features.
- **Robust:** Exception handling and type checking help build reliable programs.
- **Multithreaded:** Java supports execution using multiple threads.
- **Portable:** Java defines consistent language and runtime behaviour.
- **High performance:** JIT compilation helps improve execution performance.
- **Distributed:** Java provides networking APIs for distributed applications.
- **Dynamic:** Classes can be loaded when needed at runtime.
"""
            },
            {
                "heading": "4. Java program execution",
                "body": """
Java execution involves three important stages:

**Step 1 — Source code:** The programmer writes a `.java` file.

**Step 2 — Compilation:** The Java compiler (`javac`) converts
source code into bytecode, normally stored in a `.class` file.

**Step 3 — Execution:** The JVM loads and executes the bytecode.

Related concepts:

- JDK provides development tools, including the compiler.
- JRE refers to the runtime environment.
- JVM executes Java bytecode.
- Bytecode is the intermediate instruction format.
"""
            },
            {
                "heading": "5. First Java program",
                "body": """
This is a complete Java program. Save it as `Main.java`.

The public class name and filename must match.
"""
            }
        ],
        "code": """public class Main {
    public static void main(String[] args) {
        System.out.println("Welcome to Java!");
        System.out.println("Welcome to STUDYNEST");
    }
}""",
        "output": """Welcome to Java!
Welcome to STUDYNEST""",
        "related": [
            ("JDK — Java Development Kit", "jdk"),
            ("JRE — Java Runtime Environment", "jre"),
            ("JVM — Java Virtual Machine", "jvm"),
            ("Bytecode", "bytecode"),
            ("History of Java", "java_history")
        ],
        "exam_points": [
            "Java was developed by James Gosling and his team at Sun Microsystems.",
            "Java source files use the .java extension.",
            "Compiled Java bytecode is generally stored in .class files.",
            "The JVM executes Java bytecode.",
            "Java follows the Write Once, Run Anywhere principle."
        ]
    },

    "java_history": {
        "title": "History and Features of Java",
        "unit": "Unit I — Java Fundamentals",
        "sections": [
            {
                "heading": "1. Origin of Java",
                "body": """
Java was developed at **Sun Microsystems** by a team led
by **James Gosling**.

The project originally started in 1991 under the name
**Green Project**.

The language was initially called **Oak**. Later, it was
renamed Java.

Java was officially introduced in 1995.

Sun Microsystems was acquired by Oracle in 2010, and Java
development is now maintained under Oracle's stewardship
along with the broader Java ecosystem.
"""
            },
            {
                "heading": "2. Important historical points",
                "body": """
- 1991: Green Project began.
- 1991: The language was initially known as Oak.
- 1995: Java was officially introduced.
- 1996: JDK 1.0 was released.
- 2010: Oracle acquired Sun Microsystems.
"""
            },
            {
                "heading": "3. Features of Java",
                "body": """
**Object-oriented:** Java supports classes, objects,
inheritance, polymorphism, abstraction and encapsulation.

**Platform independent:** Bytecode can be executed by a
compatible JVM on different operating systems.

**Robust:** Java offers exception handling, strong type
checking and automatic memory management.

**Secure:** Java uses bytecode verification and runtime
security mechanisms.

**Multithreaded:** Multiple threads can execute
concurrently within an application.

**Portable:** Java aims for consistent behaviour across
supported platforms.

**High performance:** Just-In-Time compilation can
translate frequently executed bytecode into native code.
"""
            }
        ],
        "related": [
            ("What is Java?", "java_intro"),
            ("JDK", "jdk"),
            ("JRE", "jre"),
            ("JVM", "jvm")
        ],
        "exam_points": [
            "James Gosling is known as the Father of Java.",
            "Java was initially named Oak.",
            "Java was officially introduced in 1995.",
            "The Green Project began in 1991."
        ]
    },

    "jdk": {
        "title": "JDK — Java Development Kit",
        "unit": "Unit I — Java Fundamentals",
        "sections": [
            {
                "heading": "1. What is JDK?",
                "body": """
**JDK stands for Java Development Kit.**

It is the software development kit used to develop Java
applications.

It contains tools required by programmers to write,
compile, debug and run Java programs.

The most important tool is the Java compiler called
`javac`.
"""
            },
            {
                "heading": "2. Important JDK tools",
                "body": """
- **javac:** Compiles Java source code into bytecode.
- **java:** Launches a Java application.
- **javadoc:** Generates documentation from source comments.
- **jar:** Creates and manages Java archive files.
- **jshell:** Provides an interactive Java shell.
- **jdb:** Java debugger.
"""
            },
            {
                "heading": "3. How JDK works",
                "body": """
Suppose you create a file called `Main.java`.

When you execute:

`javac Main.java`

The Java compiler produces `Main.class`.

Then execute:

`java Main`

The Java launcher starts the program using the JVM.
"""
            }
        ],
        "code": """public class Main {
    public static void main(String[] args) {
        System.out.println("JDK compiles Java code.");
    }
}""",
        "output": "JDK compiles Java code.",
        "related": [
            ("What is Java?", "java_intro"),
            ("JRE", "jre"),
            ("JVM", "jvm"),
            ("Bytecode", "bytecode")
        ],
        "exam_points": [
            "JDK stands for Java Development Kit.",
            "javac is the Java compiler.",
            "JDK provides tools for Java development."
        ]
    },

    "jre": {
        "title": "JRE — Java Runtime Environment",
        "unit": "Unit I — Java Fundamentals",
        "sections": [
            {
                "heading": "1. What is JRE?",
                "body": """
**JRE stands for Java Runtime Environment.**

It provides the runtime components needed to run Java
applications.

It includes the JVM and supporting libraries and
resources required by Java applications.

Traditionally, JRE was distributed as a separate package.
Modern Java distributions may provide runtime images
without a separately installed JRE package.
"""
            },
            {
                "heading": "2. Main purpose of JRE",
                "body": """
The main purpose of JRE is to provide the environment
required for executing Java applications.

A user who only needs to run a Java application does not
normally need the full set of development tools such as
the Java compiler.
"""
            }
        ],
        "related": [
            ("What is Java?", "java_intro"),
            ("JDK", "jdk"),
            ("JVM", "jvm"),
            ("Bytecode", "bytecode")
        ],
        "exam_points": [
            "JRE stands for Java Runtime Environment.",
            "JRE provides the environment for running Java applications.",
            "JRE includes JVM and supporting runtime libraries."
        ]
    },

    "jvm": {
        "title": "JVM — Java Virtual Machine",
        "unit": "Unit I — Java Fundamentals",
        "sections": [
            {
                "heading": "1. What is JVM?",
                "body": """
**JVM stands for Java Virtual Machine.**

It is the virtual machine that executes Java bytecode.

JVM is an essential part of the Java runtime environment.
It provides the execution environment for Java programs.

Different operating systems have compatible JVM
implementations.
"""
            },
            {
                "heading": "2. Main functions of JVM",
                "body": """
- Loads Java class files.
- Verifies bytecode.
- Manages runtime memory.
- Executes bytecode.
- Uses garbage collection to manage memory.
- Supports runtime execution and security checks.
"""
            },
            {
                "heading": "3. JVM architecture",
                "body": """
Important JVM components include:

**Class Loader Subsystem:** Loads class files into the JVM.

**Runtime Data Areas:** Memory areas used during execution,
including heap, Java stacks, method area and program
counter registers.

**Execution Engine:** Executes bytecode using
interpretation and Just-In-Time compilation.

**Garbage Collector:** Reclaims memory occupied by
objects that are no longer reachable.

**JNI:** Java Native Interface allows Java code to interact
with native code when required.
"""
            }
        ],
        "related": [
            ("What is Java?", "java_intro"),
            ("JDK", "jdk"),
            ("JRE", "jre"),
            ("Bytecode", "bytecode")
        ],
        "exam_points": [
            "JVM stands for Java Virtual Machine.",
            "JVM executes Java bytecode.",
            "The heap is used for object allocation.",
            "Garbage collection reclaims memory from unreachable objects."
        ]
    },

    "bytecode": {
        "title": "Java Bytecode",
        "unit": "Unit I — Java Fundamentals",
        "sections": [
            {
                "heading": "1. What is Bytecode?",
                "body": """
Bytecode is the intermediate instruction format generated
by the Java compiler.

When `javac` compiles a Java source file, it normally
creates a `.class` file containing bytecode and other
class-file information.

Bytecode is designed to be executed by a compatible JVM.
"""
            },
            {
                "heading": "2. Bytecode execution process",
                "body": """
1. Write Java source code in a `.java` file.
2. Compile the source using `javac`.
3. The compiler generates a `.class` file.
4. The JVM loads and verifies the class.
5. The execution engine executes the bytecode.
"""
            },
            {
                "heading": "3. Why is Bytecode important?",
                "body": """
Bytecode helps Java achieve platform independence.

The same class file can run on different systems when
a compatible JVM is available.

The JVM implementation is platform-specific, but the
bytecode format is designed to be portable.
"""
            }
        ],
        "code": """public class Main {
    public static void main(String[] args) {
        int a = 10;
        int b = 20;

        System.out.println(a + b);
    }
}""",
        "output": "30",
        "related": [
            ("What is Java?", "java_intro"),
            ("JDK", "jdk"),
            ("JRE", "jre"),
            ("JVM", "jvm")
        ],
        "exam_points": [
            "Java bytecode is generated by the Java compiler.",
            "Bytecode is stored in class files.",
            "JVM executes bytecode.",
            "Java bytecode supports platform independence."
        ]
    }
}
