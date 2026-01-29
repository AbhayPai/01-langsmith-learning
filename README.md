# AI Mastery Training Program


## Key Takeaways
1. [State](https://docs.langchain.com/oss/python/langgraph/graph-api#state)
2. [Private State](https://docs.langchain.com/oss/python/langgraph/use-graph-api#pass-private-state-between-nodes)
3. [Nodes](https://docs.langchain.com/oss/python/langgraph/graph-api#nodes)
4. [Edges](https://docs.langchain.com/oss/python/langgraph/graph-api#edges)
5. [Conditional Edges](https://docs.langchain.com/oss/python/langgraph/graph-api#conditional-edges)
6. [Invocation](https://reference.langchain.com/python/langchain_core/runnables/?h=runnables)
7. [Chat messages](https://docs.langchain.com/oss/python/langchain/messages)
8. [Remove messages](https://docs.langchain.com/oss/python/langgraph/add-memory#delete-messages)
9. [Trim messages](https://docs.langchain.com/oss/python/langgraph/add-memory#trim-messages)
10. [Chat models](https://docs.langchain.com/oss/python/integrations/chat)
11. [Binding tools](https://docs.langchain.com/oss/python/langchain/models#tool-calling)
12. [Executing tool calls](https://docs.langchain.com/oss/python/langchain/models#tool-execution-loop)
13. [Tool Node](https://reference.langchain.com/python/langgraph/agents/#langgraph.prebuilt.tool_node.ToolNode)
14. [Tool Condition](https://reference.langchain.com/python/langgraph/agents/#langgraph.prebuilt.tool_node.tools_condition)
15. [Planing for agents](https://www.blog.langchain.com/planning-for-agents/)
16. [Tracing](https://docs.langchain.com/langsmith/observability-concepts)
17. [ReAct: Synergizing Reasoning and Acting in Language Models](https://react-lm.github.io/)
18. [Persistence](https://docs.langchain.com/oss/python/langgraph/persistence)
19. [Dataclass](https://docs.python.org/3/library/dataclasses.html)
20. [Pydantic](https://docs.pydantic.dev/latest/api/base_model/)
21. [Reducers](https://docs.langchain.com/oss/python/langgraph/graph-api/#reducers)
22. [Map Reduce](https://docs.langchain.com/oss/python/langgraph/use-graph-api#map-reduce-and-the-send-api)
23. [Streaming](https://docs.langchain.com/oss/python/langgraph/streaming)
24. [Interrupts](https://docs.langchain.com/oss/python/langgraph/interrupts#debugging-with-interrupts)
25. [Time travel](https://docs.langchain.com/oss/python/langgraph/use-time-travel)
26. [Sub Graph](https://docs.langchain.com/oss/python/langgraph/use-subgraphs)


## Understanding
1. Node: A point that represents an entity.
2. Edge: A connection between two nodes.
3. State: The current condition of a node or edge
4. To define structured data, you can use state and following state can be used:
   1. TypedDict: A type hint that describes the shape of a dictionary (for static type checking only)
   2. Dataclass: A lightweight class for storing data with auto-generated methods (runtime, no validation)
   3. Pydantic: A data model that validates and parses data at runtime using Python type hints.
5. Use Reducers or Custom Reducers when simultaneous updates needs to happen in parallel
6. Chat message contents can be removed, add, rewrite trimmed or filtered to restrict total number of usages for a tokens in chat models.
7. Using breakpoint in streaming messages or in between nodes or tool calls


## Prerequisite for this project
1. Python 3.11
2. Jupyter notebook
3. pip

## Readiness for this project
```
pip install -r requirements.txt
```
