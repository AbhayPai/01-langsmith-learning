import operator
from typing import Annotated, NotRequired
from typing_extensions import TypedDict

from langchain_core.messages import HumanMessage, SystemMessage
from langchain_community.document_loaders import WikipediaLoader
from langchain_tavily import TavilySearch
from langchain_openai import ChatOpenAI
from langgraph.graph import StateGraph, START, END

# -----------------------------
# LLM setup
# -----------------------------
llm = ChatOpenAI(model="gpt-4o", temperature=0)

# -----------------------------
# State definition
# -----------------------------
class State(TypedDict):
    """
    This is the shared state passed between nodes.
    - question: user question (required)
    - context: collected documents from different sources
    - answer: final LLM response
    """
    question: str
    context: NotRequired[Annotated[list[str], operator.add]]
    answer: NotRequired[str]

# -----------------------------
# Helper: format documents
# -----------------------------
def format_docs(docs):
    """
    Converts search results into a readable XML-like format
    so the LLM can easily consume them.
    """
    return "\n\n---\n\n".join(docs)

# -----------------------------
# Web search node (Tavily)
# -----------------------------
def search_web(state: State):
    """Search the web using Tavily"""
    tavily = TavilySearch(max_results=3)
    results = tavily.invoke({"query": state["question"]}).get("results", [])

    docs = [
        f'<Document href="{r["url"]}">\n{r["content"]}\n</Document>'
        for r in results
    ]

    return {"context": [format_docs(docs)]}

# -----------------------------
# Wikipedia search node
# -----------------------------
def search_wikipedia(state: State):
    """Search Wikipedia for relevant pages"""
    pages = WikipediaLoader(
        query=state["question"],
        load_max_docs=2
    ).load()

    docs = [
        f'<Document source="{p.metadata["source"]}" page="{p.metadata.get("page", "")}">\n'
        f'{p.page_content}\n</Document>'
        for p in pages
    ]

    return {"context": [format_docs(docs)]}

# -----------------------------
# Answer generation node
# -----------------------------
def generate_answer(state: State):
    """Generate the final answer using collected context"""
    prompt = f"""
    Answer the following question using the provided context.

    Question:
    {state['question']}

    Context:
    {state['context']}
    """

    response = llm.invoke([
        SystemMessage(content=prompt),
        HumanMessage(content="Provide a concise and accurate answer.")
    ])

    return {"answer": response.content}

# -----------------------------
# Build the LangGraph
# -----------------------------
builder = StateGraph(State)

# Register nodes
builder.add_node("search_web", search_web)
builder.add_node("search_wikipedia", search_wikipedia)
builder.add_node("generate_answer", generate_answer)

# Define flow
builder.add_edge(START, "search_web")
builder.add_edge(START, "search_wikipedia")
builder.add_edge("search_web", "generate_answer")
builder.add_edge("search_wikipedia", "generate_answer")
builder.add_edge("generate_answer", END)

# Compile graph
graph = builder.compile()
