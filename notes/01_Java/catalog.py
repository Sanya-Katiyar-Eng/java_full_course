
import importlib

# Load original syllabus and existing notes.
legacy = importlib.import_module(
    "notes.01_Java.legacy_notes"
)

UNITS = legacy.UNITS.copy()
NOTES = legacy.NOTES.copy()

# Import all Unit I topic files.
UNIT_1_MODULES = [
    "01_java_introduction",
    "02_java_history",
    "03_jdk",
    "04_jre",
    "05_jvm",
    "06_bytecode",
    "07_java_environment",
    "08_first_java_program",
    "09_data_types",
    "10_variables",
    "11_type_conversion",
    "12_operators",
    "13_decision_statements",
    "14_loops",
    "15_jump_statements",
    "16_variable_scope",
]

# Import Unit II topic files.
UNIT_2_MODULES = [
    "01_oop_introduction",
]

# Load all topic modules automatically.
TOPIC_MODULES = []

for module_name in UNIT_1_MODULES:
    TOPIC_MODULES.append(
        f"notes.01_Java.unit_01_fundamentals.{module_name}"
    )

for module_name in UNIT_2_MODULES:
    TOPIC_MODULES.append(
        f"notes.01_Java.unit_02_oop.{module_name}"
    )

for module_path in TOPIC_MODULES:
    module = importlib.import_module(module_path)

    if hasattr(module, "NOTES"):
        NOTES.update(module.NOTES)

# Add Unit II if it does not already exist.
unit_2_exists = any(
    unit["id"] == "unit2"
    for unit in UNITS
)

if not unit_2_exists:
    UNITS.append({
        "id": "unit2",
        "title": "Unit II — Object-Oriented Programming",
        "description": (
            "Classes, objects, methods, constructors, "
            "arrays, strings and object-oriented concepts."
        ),
        "topics": [
            ("oop_intro", "Introduction to Object-Oriented Programming", False),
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
            ("array_operations", "Array Operations and Utility Methods", False),
            ("strings_intro", "Introduction to Strings", False),
            ("string_methods", "String Methods", False),
            ("string_comparison", "String Comparison", False),
            ("string_immutability", "String Immutability", False),
            ("stringbuffer", "StringBuffer", False),
            ("stringbuilder", "StringBuilder", False),
            ("wrapper_classes", "Wrapper Classes", False),
            ("string_array_problems", "String and Array Programming", False),
        ]
    })

# Automatically unlock topics whose notes exist.
for unit in UNITS:
    updated_topics = []

    for topic_id, title, available in unit["topics"]:
        available = topic_id in NOTES

        updated_topics.append(
            (topic_id, title, available)
        )

    unit["topics"] = updated_topics
