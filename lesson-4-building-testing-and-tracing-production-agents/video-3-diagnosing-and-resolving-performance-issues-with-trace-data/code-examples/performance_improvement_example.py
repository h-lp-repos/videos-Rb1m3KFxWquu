"""
Example: Optimizing performance in a LangChain multi-agent workflow using trace insights.
"""

from langchain import OpenAI, AgentExecutor
from langfuse.tracing import Tracer, TraceContext

# Initialize tracer
tracer = Tracer(public_key="YOUR_PUBLIC_KEY", secret_key="YOUR_SECRET_KEY")

# Optimized prompts and parallel execution
optimizations = {
    "prompt_template": "Optimized prompt with reduced tokens",
    "parallel": True
}

with TraceContext(tracer, name="performance-optimized-workflow"):
    agent = OpenAI(temperature=0)
    # Example of parallel execution or optimized calls
    results = agent.run_batch(["Input A", "Input B"], **optimizations)
    for res in results:
        print(res)
