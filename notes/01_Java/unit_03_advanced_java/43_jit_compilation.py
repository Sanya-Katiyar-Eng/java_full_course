
NOTES = {
    "jit_compilation": {
        "title": "JIT Compilation in Java",
        "content": [
            {
                "heading": "1. Introduction",
                "text": """
JIT stands for Just-In-Time Compiler.

It is a component of the JVM execution engine.

JIT compiles frequently executed bytecode into native machine code during program execution.

This improves performance compared with interpreting every instruction repeatedly.
"""
            },
            {
                "heading": "2. Interpreter vs JIT Compiler",
                "text": """
Interpreter:
- Executes bytecode instruction by instruction.
- Can begin execution without compiling the entire method into native code.
- Repeated interpretation can be slower for frequently executed code.

JIT Compiler:
- Identifies frequently executed code.
- Compiles selected code into native machine code.
- Helps improve performance during repeated execution.
"""
            },
            {
                "heading": "3. Working of JIT",
                "text": """
A simplified execution process:

1. Java source code is compiled into bytecode.
2. JVM loads the class.
3. The execution engine starts executing bytecode.
4. Runtime profiling identifies frequently executed code.
5. JIT compiles selected code into native machine code.
6. JVM can execute the compiled code more efficiently.

Frequently executed methods or loops are often called hot code.
"""
            },
            {
                "heading": "4. HotSpot Compiler",
                "text": """
HotSpot is a widely used JVM implementation.

It uses runtime profiling and compilation to optimize frequently executed code.

Common compilation modes include:

Client-style compilation:
Historically focused on faster startup and lighter optimization.

Server-style compilation:
Historically focused on stronger optimization for long-running applications.

Modern JVMs may use tiered compilation, combining different compilation levels.
"""
            },
            {
                "heading": "5. Advantages of JIT",
                "text": """
1. Improves execution speed.
2. Optimizes frequently executed code.
3. Uses runtime information for optimization.
4. Can reduce repeated interpretation overhead.
"""
            },
            {
                "heading": "6. Interpreter, JIT and AOT",
                "text": """
Interpreter:
Executes bytecode at runtime.

JIT:
Compiles selected code during runtime.

AOT (Ahead-Of-Time) Compilation:
Compiles code before application execution.

These techniques differ mainly in when compilation occurs.
"""
            },
            {
                "heading": "7. Important Exam Points",
                "text": """
- JIT means Just-In-Time.
- JIT is part of the JVM execution engine.
- JIT compiles selected bytecode into native machine code.
- Hot code means frequently executed code.
- Runtime profiling helps identify optimization opportunities.
- AOT compilation occurs before execution.
"""
            }
        ],
        "related": (
            ("JVM Architecture", "jvm_architecture"),
            ("Bytecode", "bytecode"),
            ("JVM", "jvm"),
            ("Garbage Collection", "garbage_collection")
        )
    }
}
