from langchain_core.messages import HumanMessage
from langchain.chat_models import init_chat_model


class RAGPipeline:
    def __init__(self,
                 retriever,
                 model_name: str = "groq:llama-3.1-8b-instant"):

        self.retriever = retriever
        self.model = init_chat_model(model_name)

    def generate(self, query: str):

        docs = self.retriever.retrieve(query)

        if not docs:
            return "No relevant context found."

        context = "\n\n".join([doc["content"] for doc in docs])

        prompt = f"""
        You are a helpful AI assistant.
        Answer ONLY using the provided context.
        If the answer is not found, say "I don't know".

        Context:
        {context}

        Question:
        {query}

        Answer:
        """

        response = self.model.invoke([HumanMessage(content=prompt)])
        return response.content
