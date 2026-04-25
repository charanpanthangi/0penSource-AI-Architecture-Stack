from __future__ import annotations


class PromptManager:
    BASE_SYSTEM_PROMPT = (
        "You are a practical AI systems assistant. Be concise, accurate, and cite sources when provided."
    )

    @staticmethod
    def for_chat(user_query: str) -> str:
        return f"{PromptManager.BASE_SYSTEM_PROMPT}\n\nUser query: {user_query}"

    @staticmethod
    def for_rag(user_query: str, context: str) -> str:
        return (
            f"{PromptManager.BASE_SYSTEM_PROMPT}\n"
            "Use only provided context when possible and mention uncertainty when missing data.\n\n"
            f"Context:\n{context}\n\nQuestion: {user_query}"
        )
