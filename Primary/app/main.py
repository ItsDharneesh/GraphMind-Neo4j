import os
from dotenv import load_dotenv

from langchain_community.graphs import Neo4jGraph
from langchain_openai import ChatOpenAI
from langchain_community.chains.graph_qa.cypher import GraphCypherQAChain

load_dotenv()

# 1️⃣ Connect Neo4j
graph = Neo4jGraph(
    url=os.getenv("NEO4J_URI"),
    username=os.getenv("NEO4J_USERNAME"),
    password=os.getenv("NEO4J_PASSWORD"),
    refresh_schema=True
)

# 2️⃣ Load OpenAI LLM
llm = ChatOpenAI(
    model="gpt-4o",
    temperature=0
)

# 3️⃣ Create Chain
chain = GraphCypherQAChain.from_llm(
    llm=llm,
    graph=graph,
    verbose=True,
    allow_dangerous_requests=True
)

# 4️⃣ Manual Chat History
chat_history = []

def ask(question: str):
    global chat_history

    # Combine previous conversation into context
    history_text = ""
    for turn in chat_history:
        history_text += f"User: {turn['user']}\nAssistant: {turn['assistant']}\n"

    enhanced_question = history_text + f"User: {question}"

    result = chain.invoke({"query": enhanced_question})

    answer = result["result"]

    # Store conversation
    chat_history.append({
        "user": question,
        "assistant": answer
    })

    return answer


if __name__ == "__main__":
    while True:
        q = input("\nAsk a question (or type exit): ")
        if q.lower() == "exit":
            break

        response = ask(q)
        print("\nAnswer:\n", response)
