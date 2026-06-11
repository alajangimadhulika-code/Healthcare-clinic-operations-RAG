import streamlit as st

from rag_chatbot import answer_question


st.set_page_config(
    page_title="Healthcare RAG Chatbot",
    page_icon="🏥",
    layout="wide",
)


st.title("Healthcare RAG Chatbot")
st.caption("Domain-specific RAG chatbot using 50 healthcare clinic operation documents.")

with st.sidebar:
    st.header("Project")
    st.write("Module 6: Domain-specific RAG chatbot")
    st.write("Documents: 50 local healthcare source files")
    top_k = st.slider("Retrieved documents", min_value=1, max_value=10, value=5)


default_question = "What follow-up is recommended after changing hypertension medication?"
question = st.text_area("User question", value=default_question, height=100)

if st.button("Ask", type="primary"):
    if not question.strip():
        st.warning("Please enter a question.")
    else:
        with st.spinner("Retrieving sources and generating answer..."):
            result = answer_question(question.strip(), top_k=top_k)

        st.subheader("Answer")
        st.write(result["answer"])

        st.subheader("Sources")
        if result["sources"]:
            for source in result["sources"]:
                st.write(
                    f"{source['rank']}. **{source['doc_id']}** - "
                    f"{source['title']} "
                    f"(score: {source['score']})"
                )
        else:
            st.write("No sources found.")

        col1, col2 = st.columns([1, 3])
        with col1:
            st.metric("Confidence", result["confidence"])
        with col2:
            st.write("**Retrieved Context Summary**")
            st.write(result["retrieved_context_summary"])

        with st.expander("Raw retrieved documents"):
            for item in result["retrieved"]:
                st.write(
                    f"Rank {item.rank}: **{item.document.doc_id}** - "
                    f"{item.document.title} | Score: {item.score:.4f}"
                )

