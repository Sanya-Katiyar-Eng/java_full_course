
import importlib
from copy import deepcopy


# ============================================================
# 1. LOAD LEGACY NOTES
# ============================================================

legacy = importlib.import_module(
    "notes.01_Java.legacy_notes"
)

UNITS = deepcopy(legacy.UNITS)
NOTES = deepcopy(legacy.NOTES)


# ============================================================
# 2. ALL TOPIC MODULES
# ============================================================

TOPIC_MODULES = [

    # --------------------------------------------------------
    # UNIT I - JAVA FUNDAMENTALS
    # --------------------------------------------------------

    "notes.01_Java.unit_01_fundamentals.07_java_environment",
    "notes.01_Java.unit_01_fundamentals.08_first_java_program",
    
    "notes.01_Java.unit_01_fundamentals.09_data_types",
    "notes.01_Java.unit_01_fundamentals.10_variables",
    "notes.01_Java.unit_01_fundamentals.11_type_conversion",
    "notes.01_Java.unit_01_fundamentals.12_operators",
    "notes.01_Java.unit_01_fundamentals.13_decision_statements",
    "notes.01_Java.unit_01_fundamentals.14_loops",
    "notes.01_Java.unit_01_fundamentals.15_jump_statements",
    "notes.01_Java.unit_01_fundamentals.16_variable_scope",

    # --------------------------------------------------------
    # UNIT II - OBJECT-ORIENTED PROGRAMMING
    # --------------------------------------------------------

    "notes.01_Java.unit_02_oop.01_opp_introduction",
    "notes.01_Java.unit_02_oop.02_classes",
    "notes.01_Java.unit_02_oop.03_objects",
    "notes.01_Java.unit_02_oop.04_methods",
    "notes.01_Java.unit_02_oop.05_method_overloading",
    "notes.01_Java.unit_02_oop.06_constructors",
    "notes.01_Java.unit_02_oop.07_this_keyword",
    "notes.01_Java.unit_02_oop.08_static_members",
    "notes.01_Java.unit_02_oop.09_garbage_collection",
    "notes.01_Java.unit_02_oop.10_arrays_introduction",
    "notes.01_Java.unit_02_oop.11_one_dimensional_arrays",
    "notes.01_Java.unit_02_oop.12_two_dimensional_arrays",
    "notes.01_Java.unit_02_oop.13_multidimensional_arrays",
    "notes.01_Java.unit_02_oop.14_jagged_arrays",
    "notes.01_Java.unit_02_oop.15_array_of_objects",
    "notes.01_Java.unit_02_oop.16_array_operations",
    "notes.01_Java.unit_02_oop.17_strings_introduction",
    "notes.01_Java.unit_02_oop.18_string_methods",
    "notes.01_Java.unit_02_oop.19_string_comparison",
    "notes.01_Java.unit_02_oop.20_string_immutability",
    "notes.01_Java.unit_02_oop.21_stringbuffer",
    "notes.01_Java.unit_02_oop.22_stringbuilder",
    "notes.01_Java.unit_02_oop.23_wrapper_classes",
    "notes.01_Java.unit_02_oop.24_string_array_problems",

    # --------------------------------------------------------
    # UNIT III - ADVANCED JAVA
    # --------------------------------------------------------

    "notes.01_Java.unit_03_advanced_java.01_interfaces",
    "notes.01_Java.unit_03_advanced_java.02_exception_handling",
    "notes.01_Java.unit_03_advanced_java.03_throw_throws_finally",
    "notes.01_Java.unit_03_advanced_java.04_custom_exceptions",
    "notes.01_Java.unit_03_advanced_java.05_multithreading",
    "notes.01_Java.unit_03_advanced_java.06_thread_lifecycle_methods",
    "notes.01_Java.unit_03_advanced_java.07_synchronization",
    "notes.01_Java.unit_03_advanced_java.08_inter_thread_communication",
    "notes.01_Java.unit_03_advanced_java.09_race_conditions_deadlock",
    "notes.01_Java.unit_03_advanced_java.10_collections_framework",
    "notes.01_Java.unit_03_advanced_java.11_generics",
    "notes.01_Java.unit_03_advanced_java.12_bounded_types_wildcards",
    "notes.01_Java.unit_03_advanced_java.13_jdbc",
    "notes.01_Java.unit_03_advanced_java.14_list_implementations",
    "notes.01_Java.unit_03_advanced_java.15_set_queue_implementations",
    "notes.01_Java.unit_03_advanced_java.16_map_implementations",
    "notes.01_Java.unit_03_advanced_java.17_lambda_expressions",
    "notes.01_Java.unit_03_advanced_java.18_functional_interfaces",
    "notes.01_Java.unit_03_advanced_java.19_streams_api",
    "notes.01_Java.unit_03_advanced_java.20_annotations",
    "notes.01_Java.unit_03_advanced_java.21_reflection_api",
    "notes.01_Java.unit_03_advanced_java.22_enum_types",
    "notes.01_Java.unit_03_advanced_java.23_date_time_api",
    "notes.01_Java.unit_03_advanced_java.24_regular_expressions",
    "notes.01_Java.unit_03_advanced_java.25_networking_in_java",
    "notes.01_Java.unit_03_advanced_java.26_serialization_deserialization",
    "notes.01_Java.unit_03_advanced_java.27_transient_volatile_keywords",
    "notes.01_Java.unit_03_advanced_java.28_concurrency_utilities",
    "notes.01_Java.unit_03_advanced_java.29_atomic_variables",
    "notes.01_Java.unit_03_advanced_java.30_locks_and_conditions",
    "notes.01_Java.unit_03_advanced_java.31_concurrent_collections",
    "notes.01_Java.unit_03_advanced_java.32_semaphores",
    "notes.01_Java.unit_03_advanced_java.33_latches_and_barriers",
    "notes.01_Java.unit_03_advanced_java.34_thread_local",
    "notes.01_Java.unit_03_advanced_java.35_phaser",
    "notes.01_Java.unit_03_advanced_java.36_exchanger",
    "notes.01_Java.unit_03_advanced_java.37_completable_future_advanced",
    "notes.01_Java.unit_03_advanced_java.38_java_modules",
    "notes.01_Java.unit_03_advanced_java.39_nested_classes",
    "notes.01_Java.unit_03_advanced_java.40_anonymous_classes_and_lambdas",
    "notes.01_Java.unit_03_advanced_java.41_jvm_architecture",
    "notes.01_Java.unit_03_advanced_java.42_class_loading_mechanism",
    "notes.01_Java.unit_03_advanced_java.43_jit_compilation",
    "notes.01_Java.unit_03_advanced_java.44_garbage_collection_algorithms",
    "notes.01_Java.unit_03_advanced_java.45_java_memory_leaks",
    "notes.01_Java.unit_03_advanced_java.46_java_memory_management",
    "notes.01_Java.unit_03_advanced_java.47_java_security_fundamentals",
    "notes.01_Java.unit_03_advanced_java.48_java_cryptography_api",
    "notes.01_Java.unit_03_advanced_java.49_digital_signatures_and_certificates",
]


# ============================================================
# 3. IMPORT AND MERGE ALL NOTES
# ============================================================

for module_name in TOPIC_MODULES:

    module = importlib.import_module(module_name)

    if not hasattr(module, "NOTES"):
        raise AttributeError(
            f"{module_name} does not contain a NOTES dictionary."
        )

    if not isinstance(module.NOTES, dict):
        raise TypeError(
            f"{module_name}: NOTES must be a dictionary."
        )

    NOTES.update(module.NOTES)


# ============================================================
# 4. UNIT I - JAVA FUNDAMENTALS
# ============================================================

UNIT_I = {
    "id": "unit1",
    "title": "Unit I — Java Fundamentals",
    "description": (
        "Introduction, history, architecture, environment "
        "and core Java programming concepts."
    ),
    "topics": [

        ("java_intro", "Introduction to Java", False),
        ("java_history", "History and Features of Java", False),
        ("jdk", "Java Development Kit (JDK)", False),
        ("jre", "Java Runtime Environment (JRE)", False),
        ("jvm", "Java Virtual Machine (JVM)", False),
        ("bytecode", "Java Bytecode", False),
        ("java_environment", "Java Environment and Installation", False),
        ("first_program", "Structure of First Java Program", False),
        ("data_types", "Data Types", False),
        ("variables", "Variables, Constants and Literals", False),
        ("type_conversion", "Type Conversion and Casting", False),
        ("operators", "Operators and Precedence", False),
        ("decision", "Decision Making Statements", False),
        ("loops", "Loops in Java", False),
        ("jump", "Jump Statements", False),
        ("scope", "Variable Scope", False),
    ]
}


# ============================================================
# 5. UNIT II - OBJECT-ORIENTED PROGRAMMING
# ============================================================

UNIT_II = {
    "id": "unit2",
    "title": "Unit II — Object-Oriented Programming",
    "description": (
        "OOP fundamentals, classes, objects, methods, "
        "constructors, arrays, strings and wrapper classes."
    ),
    "topics": [

        ("oop_intro", "Introduction to OOP", False),
        ("classes", "Classes in Java", False),
        ("objects", "Objects in Java", False),
        ("methods", "Methods in Java", False),
        ("method_overloading", "Method Overloading", False),
        ("constructors", "Constructors", False),
        ("this_keyword", "this Keyword", False),
        ("static_members", "Static Members", False),
        ("garbage_collection", "Garbage Collection", False),

        ("arrays_intro", "Introduction to Arrays", False),
        ("one_dimensional_array", "One-Dimensional Arrays", False),
        ("two_dimensional_array", "Two-Dimensional Arrays", False),
        ("multidimensional_array", "Multidimensional Arrays", False),
        ("jagged_arrays", "Jagged Arrays", False),
        ("array_of_objects", "Array of Objects", False),
        ("array_operations", "Array Operations", False),

        ("strings_intro", "Introduction to Strings", False),
        ("string_methods", "String Methods", False),
        ("string_comparison", "String Comparison", False),
        ("string_immutability", "String Immutability", False),
        ("stringbuffer", "StringBuffer", False),
        ("stringbuilder", "StringBuilder", False),

        ("wrapper_classes", "Wrapper Classes", False),
        ("string_array_problems", "String and Array Programming Problems", False),
    ]
}


# ============================================================
# 6. UNIT III - ADVANCED JAVA
# ============================================================

UNIT_III = {
    "id": "unit3",
    "title": "Unit III — Advanced Java",
    "description": (
        "Interfaces, exception handling, multithreading, "
        "collections, JDBC, networking, JVM and other "
        "important Advanced Java concepts."
    ),
    "topics": [

        ("interfaces", "Interfaces in Java", False),
        ("exception_handling", "Exception Handling", False),
        ("throw_throws_finally", "throw, throws and finally", False),
        ("custom_exceptions", "User-Defined Exceptions", False),
        ("multithreading", "Multithreading", False),
        ("thread_lifecycle_methods", "Thread Life Cycle and Methods", False),
        ("synchronization", "Thread Synchronization", False),
        ("inter_thread_communication", "Inter-Thread Communication", False),
        ("race_conditions_deadlock", "Race Conditions and Deadlock", False),

        ("collections_framework", "Collections Framework", False),
        ("generics", "Generics in Java", False),
        ("bounded_types_wildcards", "Bounded Types and Wildcards", False),
        ("jdbc", "Java Database Connectivity (JDBC)", False),
        ("list_implementations", "List Implementations", False),
        ("set_queue_implementations", "Set and Queue Implementations", False),
        ("map_implementations", "Map Implementations", False),

        ("lambda_expressions", "Lambda Expressions", False),
        ("functional_interfaces", "Functional Interfaces", False),
        ("streams_api", "Stream API", False),

        ("annotations", "Annotations", False),
        ("reflection_api", "Reflection API", False),
        ("enum_types", "Enum Types", False),
        ("date_time_api", "Date and Time API", False),
        ("regular_expressions", "Regular Expressions", False),
        ("networking_in_java", "Networking in Java", False),

        ("serialization_deserialization", "Serialization and Deserialization", False),
        ("transient_volatile_keywords", "transient and volatile Keywords", False),
        ("concurrency_utilities", "Concurrency Utilities", False),
        ("atomic_variables", "Atomic Variables", False),
        ("locks_and_conditions", "Locks and Conditions", False),
        ("concurrent_collections", "Concurrent Collections", False),
        ("semaphores", "Semaphores", False),
        ("latches_and_barriers", "Latches and Barriers", False),
        ("thread_local", "ThreadLocal", False),
        ("phaser", "Phaser", False),
        ("exchanger", "Exchanger", False),
        ("completable_future_advanced", "CompletableFuture", False),

        ("java_modules", "Java Module System", False),
        ("nested_classes", "Nested Classes", False),
        ("anonymous_classes_and_lambdas", "Anonymous Classes and Lambda Comparison", False),

        ("jvm_architecture", "JVM Architecture", False),
        ("class_loading_mechanism", "Class Loading Mechanism", False),
        ("jit_compilation", "JIT Compilation", False),
        ("garbage_collection_algorithms", "Garbage Collection Algorithms", False),
        ("java_memory_leaks", "Memory Leaks in Java", False),
        ("java_memory_management", "Java Memory Management", False),
        ("java_security_fundamentals", "Java Security Fundamentals", False),
        ("java_cryptography_api", "Java Cryptography API", False),
        ("digital_signatures_and_certificates", "Digital Signatures and Certificates", False),
    ]
}


# ============================================================
# 7. REGISTER ALL THREE UNITS
# ============================================================

ALL_UNITS = [UNIT_I, UNIT_II, UNIT_III]

for new_unit in ALL_UNITS:

    found = False

    for index, existing_unit in enumerate(UNITS):

        if existing_unit["id"] == new_unit["id"]:
            UNITS[index] = new_unit
            found = True
            break

    if not found:
        UNITS.append(new_unit)


# ============================================================
# 8. AUTOMATICALLY UNLOCK AVAILABLE TOPICS
# ============================================================

for unit in UNITS:

    updated_topics = []

    for topic_id, title, available in unit["topics"]:

        available = topic_id in NOTES

        updated_topics.append(
            (topic_id, title, available)
        )

    unit["topics"] = updated_topics


# ============================================================
# 9. VALIDATE TOPICS AND COUNTS
# ============================================================

missing_topics = []

for unit in UNITS:

    for topic_id, title, available in unit["topics"]:

        if not available:
            missing_topics.append(
                (unit["title"], topic_id, title)
            )

if missing_topics:

    missing_report = "\n".join(
        f"{unit}: {topic_id} — {title}"
        for unit, topic_id, title in missing_topics
    )

    raise ValueError(
        "Some catalog topics do not have matching NOTES keys:\n"
        + missing_report
    )


# Check duplicate topic IDs
all_topic_ids = [
    topic_id
    for unit in UNITS
    for topic_id, title, available in unit["topics"]
]

if len(all_topic_ids) != len(set(all_topic_ids)):
    raise ValueError(
        "Duplicate topic IDs found in the catalog."
    )


# ============================================================
# 10. EXPORT
# ============================================================

__all__ = [
    "UNITS",
    "NOTES",
]
