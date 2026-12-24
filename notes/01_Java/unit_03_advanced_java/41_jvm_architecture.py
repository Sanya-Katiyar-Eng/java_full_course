
NOTES = {
    "jvm_architecture": {
        "title": "JVM Architecture",
        "content": [
            {
                "heading": "1. Introduction",
                "text": """
JVM stands for Java Virtual Machine.

It is an abstract machine that executes Java bytecode.

JVM is responsible for:
- Loading class files.
- Verifying bytecode.
- Executing bytecode.
- Managing memory.
- Performing garbage collection.

JVM provides platform independence because the same bytecode can run on different operating systems with compatible JVM implementations.
"""
            },
            {
                "heading": "2. JVM Architecture Components",
                "text": """
The major components of JVM are:

1. Class Loader Subsystem
2. Runtime Data Areas
3. Execution Engine
4. Java Native Interface (JNI)
5. Native Method Libraries
"""
            },
            {
                "heading": "3. Class Loader Subsystem",
                "text": """
The Class Loader Subsystem loads class files into JVM memory.

Its main phases are:

Loading:
Loads the class bytecode.

Linking:
Consists of three stages:
- Verification: Checks bytecode validity and safety.
- Preparation: Allocates memory for static fields and assigns default values.
- Resolution: Converts symbolic references into direct references.

Initialization:
Executes static initializers and assigns explicit static variable values.
"""
            },
            {
                "heading": "4. Runtime Data Areas",
                "text": """
JVM runtime memory is divided into several areas.

Method Area:
Stores class-level structures, runtime constant pools, method data and other class metadata.

Heap:
Stores objects and arrays. It is shared among threads.

Java Stack:
Each thread has its own stack. It stores stack frames for method calls, local variables and intermediate calculations.

PC Register:
Each thread has its own program counter register.

Native Method Stack:
Supports execution of native methods.
"""
            },
            {
                "heading": "5. Execution Engine",
                "text": """
The Execution Engine executes the bytecode.

Its major components include:

Interpreter:
Executes bytecode instruction by instruction.

JIT Compiler:
Compiles frequently executed bytecode into native machine code to improve performance.

Garbage Collector:
Automatically reclaims memory occupied by unreachable objects.
"""
            },
            {
                "heading": "6. JNI and Native Libraries",
                "text": """
JNI stands for Java Native Interface.

It allows Java code to interact with native applications and libraries written in languages such as C and C++.

Native Method Libraries contain the native code required by native methods.
"""
            },
            {
                "heading": "7. JVM Memory Summary",
                "text": """
Heap:
Shared among threads; stores objects and arrays.

Java Stack:
Private to each thread; stores method frames.

PC Register:
Private to each thread.

Native Method Stack:
Associated with native method execution.

Method Area:
Shared runtime area containing class-level information.

Important: The Method Area is a JVM specification concept. Its implementation varies between JVMs.
"""
            },
            {
                "heading": "8. Important Exam Points",
                "text": """
- JVM executes bytecode.
- Heap is shared among threads.
- Each thread has its own Java stack and PC register.
- JIT improves execution performance.
- Garbage Collector manages heap memory.
- Linking has verification, preparation and resolution stages.
- Initialization executes class initialization code.
"""
            }
        ],
        "related": (
            ("JVM", "jvm"),
            ("Bytecode", "bytecode"),
            ("Garbage Collection", "garbage_collection"),
            ("Memory Management", "memory_management")
        )
    }
}
