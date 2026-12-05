import os
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI

load_dotenv()


def get_llm():
    endpoint = os.getenv("AZURE_OPENAI_ENDPOINT").rstrip("/")

    if not endpoint.endswith("/openai/v1"):
        endpoint += "/openai/v1"

    return ChatOpenAI(
        model=os.getenv("AZURE_OPENAI_DEPLOYMENT"),
        api_key=os.getenv("AZURE_OPENAI_API_KEY"),
        base_url=endpoint,
        timeout=60,
        max_retries=2
    )


if __name__ == "__main__":
    llm = get_llm()
    response = llm.invoke(
        "Reply only with: AgentForce AI connected successfully."
    )
    print(response.content)
    