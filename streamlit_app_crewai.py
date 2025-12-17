"""Enhanced SEO Q&A Chatbot with CrewAI Integration"""

import datetime
import streamlit as st
from deta import Deta
from openai import OpenAI
from pinecone import Pinecone
from crew.crew import SEOCrew

# Initialize Pinecone client with the API key
pinecone_client = Pinecone(api_key=st.secrets["API"]["PINECONE_API_KEY"])

PINECONE_INDEX_NAME = st.secrets["API"]["PINECONE_INDEX_NAME"]
PINECONE_HOST = st.secrets["API"]["PINECONE_HOST"]

deta = Deta(st.secrets["API"]["DETA_KEY"])

client = OpenAI(api_key=st.secrets["API"]["OPEN_AI_API_KEY"])


def initialize_crew():
    """Initialize the SEO Crew for multi-agent analysis"""
    if "crew" not in st.session_state:
        st.session_state["crew"] = SEOCrew(
            openai_api_key=st.secrets["API"]["OPEN_AI_API_KEY"],
            model="gpt-3.5-turbo",  # Can be changed to gpt-4 for better results
            temperature=0.1
        )
    return st.session_state["crew"]


def display_existing_messages():
    if "messages" not in st.session_state:
        st.session_state["messages"] = []
    for message in st.session_state["messages"]:
        with st.chat_message(message["role"]):
            st.markdown(message["content"])


def add_user_message_to_session(prompt):
    if prompt:
        st.session_state["messages"].append({"role": "user", "content": prompt})
        with st.chat_message("user"):
            st.markdown(prompt)


def generate_assistant_response_original(augmented_query):
    """Original response generation using simple GPT-3.5"""
    primer = """
Your task is to answer user questions based on the information given above each question. It is crucial to cite sources accurately by using the [[number](URL)] notation after the reference. Say "I don't know" if the information is missing and be as detailed as possible. End each sentence with a period. Please begin.
              """
    with st.chat_message("assistant"):
        message_placeholder = st.empty()
        full_response = ""
        for response in client.chat.completions.create(
            model="gpt-3.5-turbo",
            temperature=0,
            messages=[
                {"role": "system", "content": primer},
                {"role": "user", "content": augmented_query},
            ],
            stream=True,
        ):
            if partial_response := response.choices[0].delta.content:
                full_response += partial_response
            message_placeholder.markdown(full_response + "▌")
        message_placeholder.markdown(full_response)

        st.session_state["messages"].append(
            {"role": "assistant", "content": full_response}
        )
    return full_response


def generate_assistant_response_crewai(query, contexts, analysis_mode="quick"):
    """Enhanced response generation using CrewAI multi-agent system

    Args:
        query: The user's SEO question
        contexts: Retrieved context from vector search
        analysis_mode: 'quick' for single agent or 'full' for multi-agent analysis
    """
    crew = initialize_crew()

    with st.chat_message("assistant"):
        message_placeholder = st.empty()

        if analysis_mode == "quick":
            message_placeholder.markdown("Analyzing your SEO question... ▌")
            full_response = crew.quick_analysis(query, contexts)
        else:
            message_placeholder.markdown(
                "Running comprehensive multi-agent SEO analysis... ▌"
            )
            result = crew.analyze_query(query, contexts)
            full_response = str(result["analysis"])

        message_placeholder.markdown(full_response)

        st.session_state["messages"].append(
            {"role": "assistant", "content": full_response}
        )
    return full_response


def get_query_embedding(query):
    """Embed the query using OpenAI's text-embedding-ada-002 engine"""
    query_embedding = (
        client.embeddings.create(input=[query], model="text-embedding-ada-002")
        .data[0]
        .embedding
    )
    return query_embedding


def get_relevant_contexts(query_embedding, index_name):
    """Retrieve relevant contexts from Pinecone"""
    # Connect to the existing index
    index = pinecone_client.Index(index_name=index_name, host=PINECONE_HOST)

    res = index.query(vector=query_embedding, top_k=6, include_metadata=True)
    contexts = []
    for item in res["matches"]:
        metadata = item["metadata"]
        text = metadata.get("text", "")
        url = metadata.get("url", "")
        title = metadata.get("title", "")
        relevance_score = item.get("score", "")
        context = {
            "search_results_text": text,
            "search_results_url": url,
            "search_results_title": title,
            "search_relevance_score": relevance_score,
        }
        contexts.append(context)

    contexts = str(contexts)
    return contexts


def augment_query(contexts, query):
    """Augment the query with retrieved contexts"""
    augmented_query = (
        f"###Search Results: \n{contexts} #End of Search Results\n\n-----\n\n {query}"
    )
    return augmented_query


def add_to_database(query, response):
    """Store query and response in Deta database"""
    db = deta.Base("topical_q_a")
    timestamp = datetime.datetime.now().strftime("%d-%m-%Y %H:%M:%S")
    db.put({"query": query, "response": response, "timestamp": timestamp})


def print_markdown_from_file(file_path):
    """Display markdown content from file"""
    with open(file_path, "r") as f:
        markdown_content = f.read()
        st.markdown(markdown_content)


def hide_streamlit_header_footer():
    """Hide Streamlit header and footer"""
    hide_st_style = """
            <style>
            #MainMenu {visibility: hidden;}
            footer {visibility: hidden;}
            header {visibility: hidden;}
            #root > div:nth-child(1) > div > div > div > div > section > div {padding-top: 0rem;}
            </style>
            """
    st.markdown(hide_st_style, unsafe_allow_html=True)


def main():
    st.title("SEO Q&A Chatbot - Agent 44 Edition")
    st.write(
        ""The great aim of education is not knowledge but action." - Herbert Spencer"
    )

    # Sidebar configuration
    with st.sidebar:
        st.header("Analysis Settings")

        # Mode selection
        analysis_mode = st.radio(
            "Analysis Mode:",
            ["Original", "CrewAI Quick", "CrewAI Full"],
            help="Original: Single GPT-3.5 response\n"
                 "CrewAI Quick: Single specialized agent\n"
                 "CrewAI Full: Multi-agent comprehensive analysis"
        )

        st.divider()

        # Focus areas for full analysis
        if analysis_mode == "CrewAI Full":
            st.subheader("Focus Areas")
            use_technical = st.checkbox("Technical SEO", value=True)
            use_content = st.checkbox("Content SEO", value=True)
            use_offpage = st.checkbox("Off-Page SEO", value=True)

        st.divider()

        st.subheader("Case Studies")
        print_markdown_from_file("case_studies.md")

    hide_streamlit_header_footer()
    display_existing_messages()

    # Main chat input
    query = st.chat_input("Ask any question related to SEO")

    if query:
        add_user_message_to_session(query)

        # Get embeddings and contexts
        query_embedding = get_query_embedding(query)
        contexts = get_relevant_contexts(
            query_embedding, index_name=PINECONE_INDEX_NAME
        )

        # Generate response based on selected mode
        if analysis_mode == "Original":
            augmented_query = augment_query(contexts, query)
            response = generate_assistant_response_original(augmented_query)
        elif analysis_mode == "CrewAI Quick":
            response = generate_assistant_response_crewai(query, contexts, "quick")
        else:  # CrewAI Full
            # Determine focus areas
            focus_areas = []
            if use_technical:
                focus_areas.append("technical")
            if use_content:
                focus_areas.append("content")
            if use_offpage:
                focus_areas.append("off_page")

            if not focus_areas:
                st.warning("Please select at least one focus area")
                return

            crew = initialize_crew()
            with st.chat_message("assistant"):
                message_placeholder = st.empty()
                message_placeholder.markdown(
                    "Running comprehensive multi-agent analysis... ▌"
                )

                result = crew.analyze_query(query, contexts, focus_areas)
                response = str(result["analysis"])

                message_placeholder.markdown(response)
                st.session_state["messages"].append(
                    {"role": "assistant", "content": response}
                )

        # Store in database
        add_to_database(query, response)


if __name__ == "__main__":
    main()
