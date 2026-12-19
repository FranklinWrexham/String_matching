
import streamlit as st
import time
import statistics
import io

from pypdf import PdfReader

from algorithm import (
    naive_string_matching,
    kmp_string_matching
)


# ==========================================
# 1. PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="String Matching Evaluator",
    page_icon="🔍",
    layout="wide"
)

st.title("String Matching Algorithm Evaluator")

st.write(
    "An experimental application for evaluating "
    "Naive String Matching and Knuth-Morris-Pratt (KMP)."
)

st.divider()


# ==========================================
# 2. DOCUMENT INPUT
# ==========================================

st.header("1. Upload or Enter Your Document")

input_method = st.radio(
    "Choose your input method:",
    ["Upload a text file", "Paste text"],
    horizontal=True
)

text = ""

if input_method == "Upload a text file":

    uploaded_file = st.file_uploader(
        "Choose a .txt file",
        type=["txt"]
    )

    if uploaded_file is not None:

        text = uploaded_file.getvalue().decode(
            "utf-8",
            errors="replace"
        )

else:

    text = st.text_area(
        "Paste your document below:",
        height=250,
        placeholder="Enter or paste your document..."
    )


# Document information

if text:

    col1, col2 = st.columns(2)

    col1.metric(
        "Document Length",
        f"{len(text):,} characters"
    )

    col2.metric(
        "Word Count",
        f"{len(text.split()):,}"
    )


st.divider()


# ==========================================
# 3. SEARCH PATTERN INPUT
# ==========================================

st.header("2. Enter Your Search Pattern")

pattern = st.text_input(
    "Search for a word or phrase:",
    placeholder="Enter your search pattern..."
)


st.divider()


# ==========================================
# 4. ALGORITHM SELECTION
# ==========================================

st.header("3. Select Algorithm")

algorithm = st.selectbox(
    "Choose the algorithm you want to evaluate:",
    [
        "Naive String Matching",
        "KMP",
        "Compare Both"
    ]
)


# ==========================================
# 5. SEARCH EXECUTION
# ==========================================

if st.button("Run Search", type="primary"):

    if not text.strip():

        st.error("Please upload or enter a document.")

    elif not pattern:

        st.error("Please enter a search pattern.")

    else:

        results = {}

        st.header("4. Search Results")

        # Select algorithms

        selected_algorithms = {}

        if algorithm in [
            "Naive String Matching",
            "Compare Both"
        ]:

            selected_algorithms["Naive"] = (
                naive_string_matching
            )

        if algorithm in ["KMP", "Compare Both"]:

            selected_algorithms["KMP"] = (
                kmp_string_matching
            )


        # Execute selected algorithms

        for name, function in selected_algorithms.items():

            execution_times = []

            matches = []
            comparisons = 0

            # Repeat search five times

            for run in range(5):

                start = time.perf_counter()

                matches, comparisons = function(
                    text,
                    pattern
                )

                end = time.perf_counter()

                execution_times.append(end - start)

            results[name] = {

                "matches": matches,

                "comparisons": comparisons,

                "execution_time": statistics.median(
                    execution_times
                )
            }


        # ==================================
        # 6. DISPLAY RESULTS
        # ==================================

        for name, result in results.items():

            st.subheader(name)

            col1, col2, col3 = st.columns(3)

            col1.metric(
                "Matches Found",
                len(result["matches"])
            )

            col2.metric(
                "Character Comparisons",
                f'{result["comparisons"]:,}'
            )

            col3.metric(
                "Median Execution Time",
                f'{result["execution_time"]:.8f} seconds'
            )

            if result["matches"]:

                st.success("Pattern found!")

                st.write("Matching positions (zero-based):")

                st.write(result["matches"])

            else:

                st.warning(
                    "The search pattern was not found."
                )

            st.divider()


        # ==================================
        # 7. COMPARE BOTH ALGORITHMS
        # ==================================

        if algorithm == "Compare Both":

            naive = results["Naive"]
            kmp = results["KMP"]

            st.header("5. Algorithm Comparison")

            if naive["matches"] == kmp["matches"]:

                st.success(
                    "Both algorithms returned identical matching positions."
                )

            else:

                st.error(
                    "The algorithms returned different matching positions."
                )

            comparison_table = {

                "Measurement": [
                    "Number of matches",
                    "Character comparisons",
                    "Median execution time (seconds)"
                ],

                "Naive": [
                    len(naive["matches"]),
                    naive["comparisons"],
                    naive["execution_time"]
                ],

                "KMP": [
                    len(kmp["matches"]),
                    kmp["comparisons"],
                    kmp["execution_time"]
                ]
            }

            st.table(comparison_table)


# ==========================================
# 8. FOOTER
# ==========================================

st.divider()

st.caption(
    "String Matching Algorithm Evaluator | "
    "Naive String Matching and KMP"
)
