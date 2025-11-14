"""
Example: Instrumenting a LangChain multi-agent workflow with Langfuse tracing.
"""

from langchain import OpenAI, AgentExecutor
from langfuse.tracing import Tracer, TraceContext

# Initialize tracer
tracer = Tracer(public_key="YOUR_PUBLIC_KEY", secret_key="YOUR_SECRET_KEY")

# Wrap your workflow in a tracing context
with TraceContext(tracer, name="multi-agent-workflow"):
    # Example: initialize your agents and execute workflow
    agent = OpenAI(temperature=0)
    result = agent.run("Your input prompt here")
    print(result)
