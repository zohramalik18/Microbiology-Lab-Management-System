import streamlit as st
from lab_logic import (
    SAMPLE_TYPES, SAMPLE_STATUSES, add_sample, search_samples,
    update_sample_status, delete_sample, count_by_status,
    count_by_type, count_records_recursive, get_sample_by_id
)

st.set_page_config(
    page_title="Microbiology Lab Management",
    page_icon="🧫",
    layout="wide"
)

# Session memory: records remain available while this app session is active.
if "samples" not in st.session_state:
    st.session_state.samples = []
if "sample_ids" not in st.session_state:
    st.session_state.sample_ids = set()

st.title("🧫 Microbiology Lab Management System")
st.write("A beginner-level laboratory record manager built with Python and Streamlit.")
st.caption("CIT concepts: conditions, loops, functions, modules, lists, tuples, dictionaries, sets and error handling.")

page = st.sidebar.radio(
    "Choose a section",
    ["Dashboard", "Add Sample", "View / Search Samples", "Update / Delete", "About Project"]
)

samples = st.session_state.samples

if page == "Dashboard":
    st.header("Dashboard")
    col1, col2, col3 = st.columns(3)
    col1.metric("Total Samples", count_records_recursive(samples))
    col2.metric("Under Testing", count_by_status(samples, "Under Testing"))
    col3.metric("Completed", count_by_status(samples, "Completed"))

    st.subheader("Samples by Type")
    type_counts = count_by_type(samples)
    if len(samples) == 0:
        st.info("No records yet. Select 'Add Sample' from the sidebar to begin.")
    else:
        for sample_type in SAMPLE_TYPES:
            st.write(f"**{sample_type}:** {type_counts.get(sample_type, 0)}")
        st.subheader("Recent Sample Records")
        for sample in samples[-5:][::-1]:
            st.write(
                f"**{sample['sample_id']}** | {sample['sample_type']} | "
                f"{sample['status']} | Received: {sample['date_received']}"
            )

elif page == "Add Sample":
    st.header("Add a New Laboratory Sample")
    with st.form("add_sample_form", clear_on_submit=True):
        sample_id = st.text_input("Sample ID", placeholder="Example: MB-001")
        sample_type = st.selectbox("Sample Type", SAMPLE_TYPES)
        source = st.text_input("Sample Source", placeholder="Example: Water sample")
        date_received = st.date_input("Date Received")
        status = st.selectbox("Sample Status", SAMPLE_STATUSES)
        notes = st.text_area("Additional Notes")
        submitted = st.form_submit_button("Add Sample")

    if submitted:
        try:
            new_sample = add_sample(
                sample_id, sample_type, source, str(date_received), status, notes,
                st.session_state.samples, st.session_state.sample_ids
            )
            st.success(f"Sample {new_sample['sample_id']} added successfully.")
        except ValueError as error:
            st.error(str(error))

elif page == "View / Search Samples":
    st.header("View and Search Sample Records")
    search_text = st.text_input("Enter Sample ID, type, source, or status")
    if search_text.strip():
        results = search_samples(samples, search_text)
    else:
        results = samples

    if len(results) == 0:
        st.info("No matching records found.")
    else:
        st.write(f"**Records found: {len(results)}**")
        for sample in results:
            with st.expander(f"{sample['sample_id']} — {sample['sample_type']}"):
                st.write(f"**Source:** {sample['source']}")
                st.write(f"**Date received:** {sample['date_received']}")
                st.write(f"**Status:** {sample['status']}")
                st.write(f"**Notes:** {sample['notes'] if sample['notes'] else 'No notes'}")

elif page == "Update / Delete":
    st.header("Update or Delete a Sample")
    if len(samples) == 0:
        st.info("There are no records to update or delete.")
    else:
        selected_id = st.selectbox(
            "Select Sample ID",
            [sample["sample_id"] for sample in samples]
        )
        selected_sample = get_sample_by_id(samples, selected_id)

        if selected_sample is not None:
            st.write(f"**Sample Type:** {selected_sample['sample_type']}")
            st.write(f"**Source:** {selected_sample['source']}")
            new_status = st.selectbox(
                "New Status",
                SAMPLE_STATUSES,
                index=SAMPLE_STATUSES.index(selected_sample["status"])
            )
            if st.button("Update Status"):
                update_sample_status(samples, selected_id, new_status)
                st.success("Sample status updated.")
                st.rerun()

            st.divider()
            st.warning("Delete permanently removes this sample from the current session.")
            confirm_delete = st.checkbox("I confirm that I want to delete this sample.")
            if st.button("Delete Sample", disabled=not confirm_delete):
                delete_sample(samples, selected_id, st.session_state.sample_ids)
                st.success("Sample deleted.")
                st.rerun()

elif page == "About Project":
    st.header("About This Project")
    st.write(
        "This project helps a teaching laboratory keep simple sample records. "
        "It demonstrates beginner Python programming concepts through a Streamlit interface."
    )
    st.subheader("Python concepts used")
    concepts = [
        "Variables and data types",
        "Conditions (if / elif / else)",
        "Loops (for)",
        "Functions",
        "Modules and imports",
        "Lists and list methods",
        "Tuples",
        "Dictionaries",
        "Sets",
        "Error handling (try / except)",
        "Linear search algorithm",
        "Recursion (counting records)"
    ]
    for concept in concepts:
        st.write("• " + concept)

    st.info(
        "Important limitation: this beginner version stores records in Streamlit session memory. "
        "It does not use a database or permanent file storage. Records may be lost when the app session ends."
    )

st.sidebar.divider()
st.sidebar.caption("CIT Beginner Project | Python + Streamlit")
