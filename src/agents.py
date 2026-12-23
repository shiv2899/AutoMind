import os
from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI
from src.tools import web_search

load_dotenv()

llm = ChatGoogleGenerativeAI(
    model="gemini-3.5-flash-lite",
    google_api_key=os.getenv("GOOGLE_API_KEY"),
)

def planner_agent(topic: str) -> list[str]:
    """
    Topic ko lekar research ke chhote-chhote search sawal banata hai.
    """
    prompt = f"""
    Tum ek research planner ho.
    Topic: {topic}

    Is topic par acchi research report banane ke liye 4 search queries banao.
    Har query alag line me likho.
    Number, bullet ya extra baat bilkul mat likho.
    Sirf 4 line me 4 query do.
    """

    response = llm.invoke(prompt)

    content = response.content
    if isinstance(content, list):
        text = "".join(
            part.get("text", "") if isinstance(part, dict) else str(part)
            for part in content
        )
    else:
        text = str(content)

    lines = text.strip().split("\n")

    queries = [line.strip("- 1234567890. ") for line in lines if line.strip()]
    return queries[:4]


def executor_agent(queries: list[str]) -> str:
    """
    Planner ki di hui har query par web search karta hai
    aur saare notes ek jagah jod deta hai.
    """
    all_notes = []

    for query in queries:
        print(f"Search kar raha hu: {query}")
        result = web_search(query, max_results=3)
        all_notes.append(f"## Query: {query}\n{result}\n")

    return "\n".join(all_notes)


def _get_text(response) -> str:
    """Gemini ke jawab se sirf text nikalta hai."""
    content = response.content
    if isinstance(content, list):
        return "".join(
            part.get("text", "") if isinstance(part, dict) else str(part)
            for part in content
        )
    return str(content)

def writer_agent(topic: str, notes: str, feedback: str = "") -> str:
    """
    Executor ke notes ko padhkar structured report likhta hai.
    """
    prompt = f"""
    Tum ek research writer ho.
    Topic: {topic}

    Neeche web search se mile notes hain:
    {notes}

    In notes ke basis par ek saaf-suthri research report likho.
    Report me ye headings rakho:
    # {topic}
    ## Introduction
    ## Key Findings
    ## Challenges
    ## Future Scope
    ## Conclusion

    Rules:
    - Write the full report in professional English only
    - Sirf notes me di gayi jaankari use karo, apne man se kuch mat jodo
    - Har section 4-6 line ka rakho
    - Asan aur professional bhasa me likho
    - Critic feedback to fix: {feedback}
    """

    response = llm.invoke(prompt)
    return _get_text(response)


def critic_agent(topic: str, notes: str, report: str) -> tuple[bool, str]:
    """
    Report ko notes se milakar check karta hai.
    Return karta hai: (approved hai ya nahi, feedback)
    """
    prompt = f"""
    You are a strict research critic.
    Topic: {topic}

    Notes from web search:
    {notes}

    Report to check:
    {report}

    Check these 3 things:
    1. Is any information in the report missing from the notes?
    2. Is any important point from the notes missing in the report?
    3. Is the report clear and well structured?

    Reply in exactly this format:
    First line: APPROVED or REJECTED
    Second line: One short line of feedback in English
    """

    response = llm.invoke(prompt)
    text = _get_text(response).strip()
    lines = [line.strip() for line in text.split("\n") if line.strip()]

    approved = lines[0].upper().startswith("APPROVED") if lines else False
    feedback = lines[1] if len(lines) > 1 else "No feedback given."

    return approved, feedback