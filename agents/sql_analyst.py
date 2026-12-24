import os
import sys

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from utils.llm_pick import pick_llm
from Models.schema import AgentSchema

# ---------------------- AI AGent Code ----------------------

def curate_ques(state: AgentSchema) -> AgentSchema:
    """Curates the user question to make it more specific and clear."""
    llm = pick_llm("low")
    user_question = state.user_question # because it is pydantic model, we can access the attributes directly
    response =llm.invoke(f"Curate the following question to make it more specific and clear: {user_question}")
    state.curated_ques = response
    return state


def prompt_query_context(state: AgentSchema) -> AgentSchema:
    """Generates a detailed prompt with SQL DB context that will help the agent to generate SQL Query."""
    llm = pick_llm("medium")
    curated_ques = state.curated_ques



