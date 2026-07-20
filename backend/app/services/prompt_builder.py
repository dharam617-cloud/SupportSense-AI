"""
Enterprise Prompt Builder
SupportSense AI
"""

from app.common.constants import SYSTEM_PROMPT
from app.rag.retriever import EnterpriseRetriever

retriever = EnterpriseRetriever()


def build_prompt(
    user_prompt: str,
    history: list,
) -> tuple[str, str]:
    """
    Build an enterprise RAG prompt.
    """

    # -----------------------------------------
    # Retrieve relevant chunks
    # -----------------------------------------

    documents = retriever.retrieve(
        query=user_prompt,
        top_k=5,
    )

    context = ""

    for doc in documents:

        context += f"""
Document:
{doc.get("source","Unknown")}

Content:
{doc.get("text","")}

----------------------------------
"""

    # -----------------------------------------
    # Conversation History
    # -----------------------------------------

    history_text = ""

    for item in history[-5:]:

        history_text += f"""
User:
{item.get("user","")}

Assistant:
{item.get("assistant","")}
"""

    # -----------------------------------------
    # Final Prompt
    # -----------------------------------------

    prompt = f"""
Use ONLY the information provided in the CONTEXT section whenever possible.

If the answer is partially available, answer using the available information.

If the answer is genuinely not present in the context, clearly state that the knowledge base does not contain enough information.

==========================
CONTEXT
==========================

{context}

==========================
Conversation History
==========================

{history_text}

==========================
User Question
==========================

{user_prompt}

"""

    return (
        SYSTEM_PROMPT,
        prompt,
    )