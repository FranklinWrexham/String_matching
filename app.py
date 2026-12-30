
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
    ["Upload a file", "Paste text"],
    horizontal=True
)

text = ""

if input_method == "Upload a file":

    uploaded_file = st.file_uploader(
        "Upload your document",
        type=["txt", "pdf", "log"]
    )

    if uploaded_file is not None:

        file_extension = uploaded_file.name.split(".")[-1].lower()

        try:

            if file_extension in ["txt", "log"]:

                text = uploaded_file.getvalue().decode(
                    "utf-8",
                    errors="replace"
                )

            elif file_extension == "pdf":

                pdf_reader = PdfReader(
                    io.BytesIO(uploaded_file.getvalue())
                )

                extracted_pages = []

                for page in pdf_reader.pages:

                    page_text = page.extract_text()

                    if page_text:
                        extracted_pages.append(page_text)

                text = "\n".join(extracted_pages)

                st.success(
                    f"PDF successfully processed! "
                    f"{len(pdf_reader.pages)} pages extracted."
                )

                if not text.strip():

                    st.warning(
                        "No extractable text found. "
                        "OCR is required for scanned PDFs."
                    )

        except Exception as e:

            st.error(f"Error processing file: {e}")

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

        # ==================================
        # EXECUTE SELECTED ALGORITHMS
        # ==================================

        try:

            for name, function in selected_algorithms.items():

                execution_times = []

                matches = []
                comparisons = 0
                preprocessing_comparisons = 0

                # Repeat search five times

                for run in range(5):

                    start = time.perf_counter()

                    if name == "KMP":

                        (
                            matches,
                            comparisons,
                            preprocessing_comparisons
                        ) = function(
                            text,
                            pattern
                        )

                    else:

                        matches, comparisons = function(
                            text,
                            pattern
                        )

                    end = time.perf_counter()

                    execution_times.append(end - start)

                # Calculate total comparisons

                total_comparisons = (
                    comparisons + preprocessing_comparisons
                )

                # Store results

                results[name] = {

                    "matches": matches,

                    "comparisons": comparisons,

                    "preprocessing_comparisons": (
                        preprocessing_comparisons
                    ),

                    "total_comparisons": total_comparisons,

                    "execution_time": statistics.median(
                        execution_times
                    )
                }

        except ValueError as e:

            st.error(f"Search error: {e}")

        # ==================================
        # 6. DISPLAY RESULTS
        # ==================================

        if results:

            for name, result in results.items():

                st.subheader(name)

                col1, col2, col3 = st.columns(3)

                col1.metric(
                    "Number of Matches",
                    len(result["matches"])
                )

                col2.metric(
                    "Search Comparisons",
                    f'{result["comparisons"]:,}'
                )

                col3.metric(
                    "Median Execution Time",
                    f'{result["execution_time"]:.8f} seconds'
                )

                if name == "KMP":

                    col1, col2 = st.columns(2)

                    col1.metric(
                        "Preprocessing Comparisons",
                        f'{result["preprocessing_comparisons"]:,}'
                    )

                    col2.metric(
                        "Total Comparisons",
                        f'{result["total_comparisons"]:,}'
                    )

                if result["matches"]:

                    st.success("Pattern found!")

                else:

                    st.warning("The search pattern was not found.")

                st.divider()

            # ==================================
            # 7. COMPARE BOTH ALGORITHMS
            # ==================================

            if algorithm == "Compare Both":

                naive = results["Naive"]
                kmp = results["KMP"]

                st.header("5. Algorithm Comparison")

                # Verify results internally

                if naive["matches"] == kmp["matches"]:

                    st.success(
                        "Both algorithms returned identical matching results."
                    )

                else:

                    st.error(
                        "The algorithms returned different matching results."
                    )

                # Comparison table

                comparison_table = {

                    "Measurement": [
                        "Search Pattern",
                        "Number of matches",
                        "Search character comparisons",
                        "Preprocessing comparisons",
                        "Total comparisons",
                        "Median execution time (seconds)"
                    ],

                    "Naive": [
                        pattern,
                        len(naive["matches"]),
                        naive["comparisons"],
                        "N/A",
                        naive["total_comparisons"],
                        naive["execution_time"]
                    ],

                    "KMP": [
                        pattern,
                        len(kmp["matches"]),
                        kmp["comparisons"],
                        kmp["preprocessing_comparisons"],
                        kmp["total_comparisons"],
                        kmp["execution_time"]
                    ]
                }

                st.subheader("Final Performance Comparison")

                st.table(comparison_table)
