
import streamlit as st
import importlib
import re


# --------------------------------------------------
# LOAD JAVA NOTES CATALOG
# --------------------------------------------------

catalog = importlib.import_module(
    "notes.01_Java.catalog"
)

UNITS = catalog.UNITS
NOTES = catalog.NOTES


# --------------------------------------------------
# NAVIGATION FUNCTIONS
# --------------------------------------------------

def go_to_home():
    st.session_state.nav = "Home"
    st.session_state.notes_current = "notes_home"
    st.session_state.notes_selected_unit = None


def go_to_notes_home():
    st.session_state.notes_current = "notes_home"
    st.session_state.notes_selected_unit = None


def open_unit(unit_index):
    st.session_state.notes_selected_unit = unit_index
    st.session_state.notes_current = "unit_topics"


def open_note(note_id):

    if note_id in NOTES:

        st.session_state.nav = "Java Notes"
        st.session_state.notes_current = note_id

        for index, unit in enumerate(UNITS):

            for topic_id, title, available in unit["topics"]:

                if topic_id == note_id:
                    st.session_state.notes_selected_unit = index
                    return


def get_display_unit_title(title):

    return re.sub(
        r"^Unit\s+[IVXLCDM]+\s*[—–:-]\s*",
        "",
        title,
        flags=re.IGNORECASE
    )


def get_available_lessons():

    lessons = []

    for unit in UNITS:

        for topic_id, title, available in unit["topics"]:

            if available and topic_id in NOTES:
                lessons.append(topic_id)

    return lessons


# --------------------------------------------------
# CATEGORY HOME PAGE
# --------------------------------------------------

def render_notes_home():

    st.title("Java Notes")

    st.caption(
        "JAVA WITH SANYA KATIYAR | STUDYNEST"
    )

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

    st.subheader("Select a Category")

    for index, unit in enumerate(UNITS):

        display_title = get_display_unit_title(
            unit["title"]
        )

        with st.container(border=True):

            col1, col2 = st.columns([5, 1])

            with col1:

                st.subheader(display_title)

                st.caption(
                    unit.get("description", "")
                )

                available_topics = sum(
                    1
                    for topic_id, title, is_available
                    in unit["topics"]
                    if is_available and topic_id in NOTES
                )

                total_topics = len(unit["topics"])

                st.caption(
                    f"{available_topics} of "
                    f"{total_topics} topics available"
                )

            with col2:

                st.write("")

                st.button(
                    "Open",
                    key=f"open_unit_{index}",
                    on_click=open_unit,
                    args=(index,),
                    use_container_width=True
                )

    st.divider()

    if st.button(
        "Back to StudyNest Home",
        use_container_width=True
    ):
        go_to_home()
        st.rerun()


# --------------------------------------------------
# UNIT TOPICS PAGE
# --------------------------------------------------

def render_unit_topics():

    unit_index = st.session_state.get(
        "notes_selected_unit"
    )

    if (
        unit_index is None
        or not isinstance(unit_index, int)
        or not (0 <= unit_index < len(UNITS))
    ):

        st.session_state.notes_current = "notes_home"
        st.rerun()
        return

    unit = UNITS[unit_index]

    display_title = get_display_unit_title(
        unit["title"]
    )

    if st.button("← Back to Categories"):

        go_to_notes_home()
        st.rerun()

    st.divider()

    st.title(display_title)

    st.write(
        unit.get("description", "")
    )

    st.divider()

    st.subheader("Topics")

    for topic_id, title, is_available in unit["topics"]:

        with st.container(border=True):

            col1, col2 = st.columns([5, 1])

            with col1:
                st.write(f"**{title}**")

            with col2:

                if is_available and topic_id in NOTES:

                    st.button(
                        "Study",
                        key=f"study_{unit_index}_{topic_id}",
                        on_click=open_note,
                        args=(topic_id,),
                        use_container_width=True
                    )

                else:

                    st.button(
                        "Locked",
                        key=f"locked_{unit_index}_{topic_id}",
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


# --------------------------------------------------
# CONTENT RENDERER
# --------------------------------------------------

def render_content(content):

    if content is None:
        return

    # Markdown/text content
    if isinstance(content, str):

        if content.strip():
            st.markdown(content)

        return

    # List content
    if isinstance(content, list):

        for item in content:

            if isinstance(item, dict):
                render_section_content(item)

            else:
                st.markdown(f"- {item}")

        return

    # Dictionary content
    if isinstance(content, dict):

        render_section_content(content)
        return

    st.write(content)


def render_section_content(section):

    if isinstance(section, str):

        render_content(section)
        return

    if not isinstance(section, dict):

        st.write(section)
        return

    heading = section.get("heading")

    if heading:
        st.subheader(heading)

    content = (
        section.get("body")
        or section.get("content")
        or section.get("text")
        or section.get("description")
    )

    if content is not None:

        render_content(content)

    elif section.get("points"):

        for point in section["points"]:
            st.markdown(f"- {point}")

    elif section.get("code"):

        st.code(
            section["code"],
            language=section.get("language", "java")
        )


# --------------------------------------------------
# LESSON CONTENT
# --------------------------------------------------

def render_lesson_content(note):

    # Format 1: Complete Markdown content
    if note.get("content"):

        render_content(
            note["content"]
        )

    # Format 2: Multiple structured sections
    elif note.get("sections"):

        for section in note["sections"]:

            render_section_content(section)

            st.write("")

    # Format 3: Direct description
    elif note.get("description"):

        render_content(
            note["description"]
        )

    else:

        st.warning(
            "Lesson content is not available."
        )


# --------------------------------------------------
# LESSON PAGE
# --------------------------------------------------

def render_lesson(note_id):

    note = NOTES.get(note_id)

    if not note:

        st.error(
            "This lesson is not available."
        )

        if st.button("Back to Java Notes"):

            go_to_notes_home()
            st.rerun()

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
            "Back to Topics",
            use_container_width=True
        ):

            st.session_state.notes_current = "unit_topics"
            st.rerun()

    st.divider()

    st.caption(
        note.get("unit", "Java")
    )

    st.title(
        note.get("title", "Java Lesson")
    )

    st.divider()

    # Main lesson content
    render_lesson_content(note)

    # Diagram
    if note.get("diagram"):

        st.divider()

        st.subheader(
            "Visual Flow Diagram"
        )

        st.graphviz_chart(
            note["diagram"],
            use_container_width=True
        )

    # Java code
    if note.get("code"):

        st.divider()

        st.subheader(
            "Java Program"
        )

        st.code(
            note["code"],
            language="java"
        )

    # Expected output
    if note.get("output"):

        st.subheader(
            "Expected Output"
        )

        st.code(
            note["output"],
            language="text"
        )

    # Exam points
    if note.get("exam_points"):

        st.divider()

        st.subheader(
            "Important Exam Points"
        )

        for point in note["exam_points"]:
            st.markdown(f"- {point}")

    # Related concepts
    if note.get("related"):

        st.divider()

        st.subheader(
            "Related Concepts"
        )

        for index, (label, target_id) in enumerate(
            note["related"]
        ):

            if target_id in NOTES:

                st.button(
                    label,
                    key=(
                        f"related_{note_id}_"
                        f"{target_id}_{index}"
                    ),
                    on_click=open_note,
                    args=(target_id,),
                    use_container_width=True
                )

    # Previous and next navigation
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


# --------------------------------------------------
# MAIN NOTES ROUTER
# --------------------------------------------------

def render_notes():

    if "notes_current" not in st.session_state:
        st.session_state.notes_current = "notes_home"

    if "notes_selected_unit" not in st.session_state:
        st.session_state.notes_selected_unit = None

    # Direct note links
    linked_note = st.query_params.get("note")

    if linked_note:

        if linked_note in NOTES:
            open_note(linked_note)

        del st.query_params["note"]

    current = st.session_state.notes_current

    if current == "notes_home":

        render_notes_home()

    elif current == "unit_topics":

        render_unit_topics()

    else:

        render_lesson(current)
