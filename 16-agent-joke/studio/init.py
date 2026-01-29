"""
This example builds a LangGraph pipeline that:
1. Takes a topic
2. Generates related sub-topics
3. Generates a joke for each sub-topic (in parallel)
4. Selects the best joke
"""

import operator
from typing import Annotated, NotRequired
from typing_extensions import TypedDict

from pydantic import BaseModel
from langchain_openai import ChatOpenAI
from langgraph.constants import Send
from langgraph.graph import START, END, StateGraph


# =========================
# Prompt templates
# =========================

SUBJECTS_PROMPT = (
    "Generate a list of 3 sub-topics that are all related to this overall topic: {topic}."
)

JOKE_PROMPT = "Generate a joke about {subject}"

BEST_JOKE_PROMPT = (
    "Below are a bunch of jokes about {topic}. "
    "Select the best one! "
    "Return the ID of the best one, starting 0 as the ID for the first joke.\n\n"
    "Jokes:\n{jokes}"
)


# =========================
# LLM configuration
# =========================

# Temperature = 0 for deterministic outputs
llm = ChatOpenAI(model="gpt-4o", temperature=0)


# =========================
# Structured outputs
# =========================

class Subjects(BaseModel):
    """LLM output for topic expansion"""
    subjects: list[str]


class Joke(BaseModel):
    """LLM output for a single joke"""
    joke: str


class BestJoke(BaseModel):
    """LLM output for selecting best joke"""
    id: int


# =========================
# Graph state definitions
# =========================

class OverallState(TypedDict):
    """
    Shared state across the whole graph
    """
    topic: str
    subjects: NotRequired[list[str]]

    # `Annotated[list, operator.add]` tells LangGraph to
    # append results instead of overwriting them
    jokes: NotRequired[Annotated[list[str], operator.add]]

    best_selected_joke: NotRequired[str]


class JokeState(TypedDict):
    """
    State passed to each joke-generation node
    """
    subject: str


# =========================
# Node functions
# =========================

def generate_topics(state: OverallState):
    """
    Given the main topic, generate 3 related sub-topics.
    """
    prompt = SUBJECTS_PROMPT.format(topic=state["topic"])
    response = llm.with_structured_output(Subjects).invoke(prompt)

    return {"subjects": response.subjects}


def generate_joke(state: JokeState):
    """
    Generate one joke for a given subject.
    This node will be executed once per subject.
    """
    prompt = JOKE_PROMPT.format(subject=state["subject"])
    response = llm.with_structured_output(Joke).invoke(prompt)

    # Return as a list so LangGraph can merge results
    return {"jokes": [response.joke]}


def select_best_joke(state: OverallState):
    """
    Select the best joke from all generated jokes.
    """
    jokes_text = "\n\n".join(state["jokes"])
    prompt = BEST_JOKE_PROMPT.format(
        topic=state["topic"],
        jokes=jokes_text
    )

    response = llm.with_structured_output(BestJoke).invoke(prompt)

    return {
        "best_selected_joke": state["jokes"][response.id]
    }


def route_to_jokes(state: OverallState):
    """
    Fan-out step:
    For each subject, send a job to the `generate_joke` node.
    """
    return [
        Send("generate_joke", {"subject": subject})
        for subject in state["subjects"]
    ]


# =========================
# Graph construction
# =========================

graph_builder = StateGraph(OverallState)

# Register nodes
graph_builder.add_node("generate_topics", generate_topics)
graph_builder.add_node("generate_joke", generate_joke)
graph_builder.add_node("select_best_joke", select_best_joke)

# Define flow
graph_builder.add_edge(START, "generate_topics")

# Conditional fan-out to joke generation
graph_builder.add_conditional_edges(
    "generate_topics",
    route_to_jokes,
    ["generate_joke"]
)

# After all jokes are generated, pick the best one
graph_builder.add_edge("generate_joke", "select_best_joke")
graph_builder.add_edge("select_best_joke", END)

# Compile graph
graph = graph_builder.compile()
