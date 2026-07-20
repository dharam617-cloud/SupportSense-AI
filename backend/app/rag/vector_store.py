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
    Build a Retrieval-Augmented prompt.
    """

    # Retrieve relevant chunks
    results = retriever.retrieve(
        query=user_prompt,
        top_k=5,
    )

    context = ""

    for item in results:

        metadata = item.get("metadata", {})

        source = metadata.get(
            "source",
            item.get("file_name", "Unknown"),
        )

        page = item.get("page", "-")

        document = item.get(
            "document",
            "",
        )

        context += f"""
Source: {source}
Page: {page}

{document}

-------------------------------------------------------

"""

    # Conversation history
    history_text = ""

    for message in history[-5:]:

        user = message.get("user", "")
        assistant = message.get("assistant", "")

        history_text += f"""
User:
{user}

Assistant:
{assistant}

"""

    prompt = f"""
You are answering using the enterprise knowledge base.

Answer using the retrieved context whenever possible.

If the context contains the answer,
provide a clear step-by-step response.

If the context only partially answers the question,
answer using the available information and mention
that additional information may be required.

Only say
"I could not find this information in the knowledge base."
if the retrieved context genuinely does not contain the answer.

========================
RETRIEVED CONTEXT
========================

{context}

========================
CONVERSATION
========================

{history_text}

========================
QUESTION
========================

{user_prompt}
"""

    return (
        SYSTEM_PROMPT,
        prompt,
    )