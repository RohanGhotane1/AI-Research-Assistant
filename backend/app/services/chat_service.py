from app.agents.planner_agent import PlannerAgent
from app.agents.researcher_agent import ResearcherAgent
from app.services.chroma_service import ChromaService
from app.services.history_service import HistoryService

class ChatService:

    @classmethod
    def chat(cls, question: str):

        search_query = PlannerAgent.plan(question)

        results = ChromaService.search(search_query, top_k = 8)

        context = "\n\n".join(results)

        answer = ResearcherAgent.answer(
            question=question,
            context=context,
        )
        HistoryService.add(
            question=question,
            search_query=search_query,
            answer=answer,
        )       

        return {
            "question": question,
            "search_query": search_query,
            "answer": answer,
        }
