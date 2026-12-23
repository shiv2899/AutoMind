import streamlit as st

from src.graph import run_automind
from src.memory import save_to_memory, search_memory, memory_count

st.set_page_config(page_title="AutoMind", page_icon="🧠", layout="wide")

st.title("🧠 AutoMind")
st.caption("AGI-Inspired Autonomous Research Agent | Planning + Tool Calling + Memory + Self-Correction")

with st.sidebar:
    st.header("Agent Memory")
    st.metric("Saved Reports", memory_count())

    memory_query = st.text_input("Purani report dhundo")
    if st.button("Search Memory") and memory_query:
        results = search_memory(memory_query)
        if results:
            for result in results:
                st.write(result[:500] + "...")
        else:
            st.info("Memory me kuch nahi mila.")

topic = st.text_input(
    "Research topic likho",
    placeholder="Example: Quantum Computing, Generative AI, Electric Vehicles",
)

if st.button("🚀 Research Shuru Karo", type="primary", disabled=not topic):
    with st.spinner("Agent kaam kar raha hai... Planner, Executor, Writer aur Critic chal rahe hain. 1-2 minute lagenge."):
        result = run_automind(topic)

    st.session_state["result"] = result
    save_to_memory(result["topic"], result["report"])
    st.success("Report taiyaar hai aur memory me save ho gayi.")

if "result" in st.session_state:
    result = st.session_state["result"]

    col1, col2, col3 = st.columns(3)
    col1.metric("Attempts", result["attempts"])
    col2.metric("Critic Decision", "APPROVED" if result["approved"] else "REJECTED")
    col3.metric("Search Queries", len(result["queries"]))

    st.info(f"Critic feedback: {result['feedback']}")

    with st.expander("Planner ne ye search queries banayi"):
        for query in result["queries"]:
            st.write(f"- {query}")

    st.markdown(result["report"])

    st.download_button(
        label="📥 Report Download Karo",
        data=result["report"],
        file_name=f"{result['topic'].replace(' ', '_')}_report.md",
        mime="text/markdown",
    )