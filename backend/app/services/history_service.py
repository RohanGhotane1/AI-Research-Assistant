from datetime import datetime


class HistoryService:

    _history: list[dict] = []

    @classmethod
    def add(
        cls,
        question: str,
        search_query: str,
        answer: str,
    ) -> None:

        cls._history.append(
            {
                "question": question,
                "search_query": search_query,
                "answer": answer,
                "timestamp": datetime.now().isoformat(),
            }
        )

    @classmethod
    def get_all(cls) -> list[dict]:
        return cls._history
    @classmethod
    def clear(cls) -> None:
        cls._history.clear()
