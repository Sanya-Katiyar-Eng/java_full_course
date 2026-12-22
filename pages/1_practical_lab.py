
import streamlit as st
import requests

from code_editor import code_editor


# ==========================================
# PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="Java Practical Lab",
    page_icon="",
    layout="wide"
)


# ==========================================
# DEFAULT JAVA PROGRAM
# ==========================================

DEFAULT_CODE = """import java.util.Scanner;

public class Main {
    public static void main(String[] args) {

        Scanner sc = new Scanner(System.in);

        System.out.print("Enter your name: ");
        String name = sc.nextLine();

        System.out.println("Hello, " + name);

        sc.close();
    }
}
"""


# ==========================================
# SESSION STATE
# ==========================================

defaults = {
    "java_code": DEFAULT_CODE,
    "java_input": "Sanya",
    "java_result": None,
    "editor_version": 0
}

for key, value in defaults.items():
    if key not in st.session_state:
        st.session_state[key] = value


# ==========================================
# CLEAR EDITOR CALLBACK
# ==========================================

def clear_editor():

    st.session_state.java_code = DEFAULT_CODE
    st.session_state.java_input = ""
    st.session_state.java_result = None

    # Change editor key only when clearing
    st.session_state.editor_version += 1


# ==========================================
# JAVA AUTOCOMPLETE SUGGESTIONS
# ==========================================

JAVA_COMPLETIONS = [
    {
        "caption": "System",
        "value": "System",
        "meta": "Java class",
        "score": 1000
    },
    {
        "caption": "System.out.println",
        "value": "System.out.println",
        "meta": "Print with new line",
        "score": 1000
    },
    {
        "caption": "System.out.print",
        "value": "System.out.print",
        "meta": "Print without new line",
        "score": 990
    },
    {
        "caption": "Scanner",
        "value": "Scanner",
        "meta": "Java class",
        "score": 980
    },
    {
        "caption": "String",
        "value": "String",
        "meta": "Java class",
        "score": 970
    },
    {
        "caption": "StringBuilder",
        "value": "StringBuilder",
        "meta": "Java class",
        "score": 960
    },
    {
        "caption": "Integer",
        "value": "Integer",
        "meta": "Wrapper class",
        "score": 950
    },
    {
        "caption": "ArrayList",
        "value": "ArrayList",
        "meta": "Collection class",
        "score": 940
    },
    {
        "caption": "HashMap",
        "value": "HashMap",
        "meta": "Collection class",
        "score": 930
    },
    {
        "caption": "public static void main",
        "value": "public static void main(String[] args) {\n    \n}",
        "meta": "Main method template",
        "score": 1000
    },
    {
        "caption": "for loop",
        "value": "for (int i = 0; i < 10; i++) {\n    \n}",
        "meta": "Loop template",
        "score": 900
    },
    {
        "caption": "while loop",
        "value": "while (condition) {\n    \n}",
        "meta": "Loop template",
        "score": 890
    },
    {
        "caption": "if else",
        "value": "if (condition) {\n    \n} else {\n    \n}",
        "meta": "Conditional template",
        "score": 880
    },
    {
        "caption": "try catch",
        "value": "try {\n    \n} catch (Exception e) {\n    e.printStackTrace();\n}",
        "meta": "Exception handling",
        "score": 870
    }
]


# ==========================================
# CUSTOM CSS
# ==========================================

st.markdown(
    """
    <style>

    .main-header {
        background: linear-gradient(120deg, #312e81, #6d28d9);
        padding: 22px;
        border-radius: 14px;
        color: white;
        margin-bottom: 20px;
    }

    .main-header h1 {
        color: white;
        margin: 0;
        font-size: 30px;
    }

    .main-header p {
        color: #ddd6fe;
        margin: 6px 0 0 0;
    }

    .console-box {
        background: #111827;
        color: #e5e7eb;
        padding: 16px;
        border-radius: 10px;
        font-family: monospace;
        white-space: pre-wrap;
        overflow-x: auto;
    }

    </style>
    """,
    unsafe_allow_html=True
)


# ==========================================
# HEADER
# ==========================================

st.markdown(
    """
    <div class="main-header">
        <h1>Java Practical Lab</h1>
        <p>Write, Compile and Run Java Programs Online</p>
    </div>
    """,
    unsafe_allow_html=True
)


# ==========================================
# EDITOR TOOLBAR
# ==========================================

col1, col2, col3 = st.columns([5, 1.2, 1.2])

with col1:
    st.subheader("Code Editor")

with col2:
    run_button = st.button(
        "Run Program",
        type="primary",
        use_container_width=True
    )

with col3:
    st.button(
        "Clear Editor",
        on_click=clear_editor,
        use_container_width=True
    )


# ==========================================
# CODE EDITOR HEIGHT
# ==========================================

code_lines = max(
    1,
    len(st.session_state.java_code.splitlines())
)

editor_height = min(
    700,
    max(260, 65 + code_lines * 20)
)


# ==========================================
# CODE EDITOR
# ==========================================

editor_response = code_editor(
    st.session_state.java_code,

    lang="java",

    theme="dracula",

    height=editor_height,

    key=f"java_editor_{st.session_state.editor_version}",

    shortcuts="vscode",

    focus=True,

    response_mode="blur",

    allow_reset=True,

    completions=JAVA_COMPLETIONS,

    options={
        "showLineNumbers": True,
        "tabSize": 4,
        "useSoftTabs": True,
        "wrap": True,
        "fontSize": 16,
        "enableBasicAutocompletion": True,
        "enableLiveAutocompletion": True,
        "enableSnippets": True,
        "highlightActiveLine": True,
        "showPrintMargin": False,
        "scrollPastEnd": 0.5
    }
)


# ==========================================
# UPDATE EDITOR CODE
# ==========================================

if isinstance(editor_response, dict):

    latest_code = editor_response.get("text")

    if isinstance(latest_code, str):
        st.session_state.java_code = latest_code


# ==========================================
# CUSTOM INPUT
# ==========================================

st.divider()

st.subheader("Custom Input")

st.caption(
    "Enter input for Scanner, BufferedReader or System.in programs."
)

st.text_area(
    "Program Input",
    key="java_input",
    height=110,
    placeholder="Enter input here..."
)


# ==========================================
# RUN JAVA PROGRAM
# ==========================================

if run_button:

    java_code = st.session_state.java_code
    program_input = st.session_state.java_input

    if not java_code.strip():

        st.warning("Please write a Java program first.")

    elif "ONLINE_COMPILER_API_KEY" not in st.secrets:

        st.error(
            "API key not found. Add ONLINE_COMPILER_API_KEY "
            "to .streamlit/secrets.toml."
        )

    elif (
        ("Scanner" in java_code or "System.in" in java_code)
        and not program_input.strip()
    ):

        st.warning(
            "Your program may require input. "
            "Please enter input in the Custom Input box."
        )

    else:

        with st.spinner("Compiling and running your Java program..."):

            try:

                api_key = st.secrets["ONLINE_COMPILER_API_KEY"]

                url = (
                    "https://api.onlinecompiler.io/api/run-code-sync/"
                )

                headers = {
                    "Authorization": api_key,
                    "Content-Type": "application/json"
                }

                payload = {
                    "compiler": "openjdk-25",
                    "code": java_code,
                    "input": program_input,
                    "time_limit": 15
                }

                response = requests.post(
                    url,
                    headers=headers,
                    json=payload,
                    timeout=45
                )

                response.raise_for_status()

                result = response.json()

                st.session_state.java_result = result

            except requests.exceptions.Timeout:

                st.session_state.java_result = {
                    "status": "error",
                    "output": "",
                    "error": "Request timed out. Please try again."
                }

            except requests.exceptions.HTTPError:

                st.session_state.java_result = {
                    "status": "error",
                    "output": "",
                    "error": (
                        f"API error: HTTP {response.status_code}\n"
                        f"{response.text[:2000]}"
                    )
                }

            except requests.exceptions.RequestException as error:

                st.session_state.java_result = {
                    "status": "error",
                    "output": "",
                    "error": str(error)
                }

            except ValueError:

                st.session_state.java_result = {
                    "status": "error",
                    "output": "",
                    "error": "Invalid response received from compiler API."
                }


# ==========================================
# OUTPUT CONSOLE
# ==========================================

if st.session_state.java_result is not None:

    result = st.session_state.java_result

    st.divider()

    st.subheader("Program Output")

    output = result.get("output", "")
    error = result.get("error", "")
    exit_code = result.get("exit_code", "N/A")
    execution_time = result.get("time", "N/A")
    status = result.get("status", "unknown")

    if output:
        st.markdown("**Output**")
        st.code(output, language="text")

    if error:
        st.markdown("**Compiler / Runtime Error**")
        st.error(error)

    if status == "success" and exit_code == 0:
        st.success("Program executed successfully.")

    elif status == "error" or exit_code not in (0, "N/A"):
        st.warning("Program finished with an error.")

    info1, info2 = st.columns(2)

    info1.metric(
        "Exit Code",
        str(exit_code)
    )

    info2.metric(
        "Execution Time",
        f"{execution_time} sec"
        if execution_time != "N/A"
        else "N/A"
    )

    if result.get("truncated"):
        st.warning("Some output was truncated by the compiler service.")
