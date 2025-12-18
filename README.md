# SEO Q&A Chatbot - CrewAI Enhanced

This Python code implements an advanced SEO chatbot that answers questions using multi-agent AI systems. The chatbot is powered by OpenAI's language models and enhanced with CrewAI's multi-agent framework, featuring specialized SEO agents equipped with real-time search capabilities.

## Features

- **Multi-Agent SEO Analysis**: Three specialized agents (Technical SEO, Content SEO, Off-Page SEO)
- **Real-Time Research**: Integrated BraveSearchTool for competitor analysis and up-to-date SEO insights
- **Vector Search**: Retrieval-augmented generation using Pinecone for context-aware responses
- **Multiple Analysis Modes**: Original single-agent, quick analysis, or full multi-agent analysis

Sources used:
- seobythesea.com
- holisticseo.digital
- guest posts published by Koray Tuğberk GÜBÜR on other publications

## Dependencies

This code uses the following libraries:
- `streamlit`: for building the user interface
- `pinecone`: for vector search and retrieving relevant text chunks
- `openai`: for generating responses to user questions
- `crewai`: multi-agent AI framework for orchestrating specialized SEO agents
- `crewai[tools]`: CrewAI tools package including BraveSearchTool
- `langchain-openai`: LangChain integration for OpenAI models

To install these libraries, use the following command:
```bash
pip install -r requirements.txt
```

## Usage

### Environment Variables

Set up the following environment variables or configure them in Streamlit secrets:
- `PINECONE_API_KEY`: Your Pinecone API key
- `PINECONE_INDEX_NAME`: Your Pinecone index name
- `PINECONE_HOST`: Your Pinecone host URL
- `OPEN_AI_API_KEY`: Your OpenAI API key
- `BRAVE_API_KEY`: Your Brave Search API key (optional, for BraveSearchTool)
- `DETA_KEY`: Your Deta database key

### Getting API Keys

- **OpenAI**: Create an account at [OpenAI](https://platform.openai.com/)
- **Pinecone**: Sign up at [Pinecone](https://www.pinecone.io/)
- **Brave Search**: Get API key at [Brave Search API](https://brave.com/search/api/)
- **Deta**: Sign up at [Deta](https://www.deta.sh/)

### Running the Application

For the original chatbot:
```bash
streamlit run streamlit_app.py
```

For the CrewAI-enhanced version with multi-agent support:
```bash
streamlit run streamlit_app_crewai.py
```

This will start the Streamlit server, and you can access the chatbot by opening a web browser and navigating to `http://localhost:8501`.

## How it Works

### Original Mode
1. User enters an SEO question
2. Question is embedded using OpenAI's text-embedding-ada-002
3. Relevant context is retrieved from Pinecone vector database
4. GPT-3.5 generates a response using the augmented query
5. Response is displayed with chat history

### CrewAI Enhanced Mode

The CrewAI version features a multi-agent system with specialized SEO experts:

#### Three Specialized Agents

1. **Technical SEO Analyst**
   - Analyzes site architecture, crawlability, and performance
   - Uses BraveSearchTool to research current best practices
   - Provides technical recommendations

2. **Content SEO Strategist**
   - Analyzes content quality, keyword optimization, and topical authority
   - Uses BraveSearchTool to research keywords and competitor content
   - Provides content optimization strategies

3. **Off-Page SEO Specialist**
   - Analyzes backlink profiles and link building opportunities
   - Uses BraveSearchTool to research competitor backlinks and PR opportunities
   - Provides off-page SEO recommendations

#### BraveSearchTool Integration

Each agent is equipped with BraveSearchTool, enabling:
- Real-time web search for current SEO trends and best practices
- Competitor analysis and benchmarking
- Discovery of link building and PR opportunities
- Research of industry-specific SEO strategies
- Up-to-date information on algorithm updates

#### Analysis Modes

- **Original**: Single GPT-3.5 response (backward compatible)
- **CrewAI Quick**: Single specialized agent for faster responses
- **CrewAI Full**: All three agents collaborate for comprehensive analysis

The chat history is saved in `st.session_state` which persists across Streamlit sessions.
