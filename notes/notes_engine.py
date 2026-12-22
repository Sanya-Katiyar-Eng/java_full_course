
import streamlit as st
import importlib


# Load the Java notes catalog.
catalog = importlib.import_module(
    "notes.01_Java.catalog"
)

UNITS = catalog.UNITS
NOTES = catalog.NOTES


def go_to_home():
    st.session_state.nav = "Home"
    st.session_state.notes_current = "notes_home"


def go_to_notes_home():
    st.session_state.notes_current = "notes_home"


def open_note(note_id):

    if note_id in NOTES:
        st.session_state.nav = "Java Notes"
        st.session_state.notes_current = note_id


def get_available_lessons():

    lessons = []

    for unit in UNITS:

        for topic_id, title, available in unit["topics"]:

            if available and topic_id in NOTES:
                lessons.append(topic_id)

    return lessons


def render_notes_home():

    st.title("Java Notes")
    st.caption("JAVA WITH SANYA KATIYAR | STUDYNEST")

    st.write(
        "Complete Java learning material with detailed "
        "explanations, diagrams, examples and practical programs."
    )

    available = len(get_available_lessons())

    total = sum(
        len(unit["topics"])
        for unit in UNITS
    )

    st.progress(
        available / total if total else 0
    )

    st.caption(
        f"{available} of {total} topics available"
    )

    st.divider()

    for unit in UNITS:

        st.subheader(unit["title"])
        st.write(unit["description"])

        for topic_id, title, is_available in unit["topics"]:

            col1, col2 = st.columns([5, 1])

            with col1:
                st.write(title)

            with col2:

                if is_available and topic_id in NOTES:

                    st.button(
                        "Study",
                        key=f"study_{topic_id}",
                        on_click=open_note,
                        args=(topic_id,),
                        use_container_width=True
                    )

                else:

                    st.button(
                        "Locked",
                        key=f"locked_{topic_id}",
                        disabled=True,
                        use_container_width=True
                    )

        st.divider()

    if st.button(
        "Back to StudyNest Home",
        use_container_width=True
    ):
        go_to_home()
        st.rerun()


def render_lesson(note_id):

    note = NOTES.get(note_id)

    if not note:

        st.error("This lesson is not available.")

        st.button(
            "Back to Java Notes",
            on_click=go_to_notes_home
        )

        return

    col1, col2 = st.columns(2)

    with col1:

        if st.button(
            "Back to StudyNest Home",
            use_container_width=True
        ):
            go_to_home()
            st.rerun()

    with col2:

        if st.button(
            "Back to Java Notes",
            use_container_width=True
        ):
            go_to_notes_home()
            st.rerun()

    st.divider()

    st.caption(note.get("unit", "Java"))
    st.title(note["title"])

    st.divider()

    for section in note.get("sections", []):

        st.subheader(section["heading"])

        st.markdown(section["body"])

        st.write("")

    if note.get("diagram"):

        st.subheader("Visual Flow Diagram")

        st.graphviz_chart(
            note["diagram"],
            use_container_width=True
        )

    if note.get("code"):

        st.subheader("Java Program")

        st.code(
            note["code"],
            language="java"
        )

    if note.get("output"):

        st.subheader("Expected Output")

        st.code(
            note["output"],
            language="text"
        )

    if note.get("exam_points"):

        st.divider()
        st.subheader("Important Exam Points")

        for point in note["exam_points"]:
            st.markdown(f"- {point}")

    if note.get("related"):

        st.divider()
        st.subheader("Related Concepts")

        for label, target_id in note["related"]:

            if target_id in NOTES:

                st.button(
                    label,
                    key=f"related_{note_id}_{target_id}",
                    on_click=open_note,
                    args=(target_id,),
                    use_container_width=True
                )

    lessons = get_available_lessons()

    if note_id in lessons:

        index = lessons.index(note_id)

        st.divider()

        previous_col, next_col = st.columns(2)

        with previous_col:

            if index > 0:

                previous_id = lessons[index - 1]

                if st.button(
                    "Previous Topic",
                    use_container_width=True
                ):
                    open_note(previous_id)
                    st.rerun()

        with next_col:

            if index < len(lessons) - 1:

                next_id = lessons[index + 1]

                if st.button(
                    "Next Topic",
                    use_container_width=True
                ):
                    open_note(next_id)
                    st.rerun()


def render_notes():

    if "notes_current" not in st.session_state:
        st.session_state.notes_current = "notes_home"

    linked_note = st.query_params.get("note")

    if linked_note:

        if linked_note in NOTES:

            st.session_state.notes_current = linked_note
            st.session_state.nav = "Java Notes"

        del st.query_params["note"]

    current = st.session_state.notes_current

    if current == "notes_home":
        render_notes_home()

    else:
        render_lesson(current)
