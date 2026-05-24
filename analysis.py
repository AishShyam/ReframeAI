from dataclasses import dataclass

from openrouter import get_reply

from parse import parse_llm_response

@dataclass
class Reflection:
    distortions: list
    severity: str
    explanation: str
    reframe: str


def calculate_severity(distortions):
    if len(distortions) >= 3:
        return "HIGH"
    elif len(distortions) >= 1:
        return "MEDIUM"
    else:
        return "LOW"


def analyse_thought(text):

    prompt = f"""

    Analyse this thought for cognitive distortions.

    Return JSON only.

    Follow formate:

     {{
        "distortions": ["fortune telling"],
        "severity": "MEDIUM",
        "explanation": "The thought predicts a negative future.",
        "reframe": "One setback does not define the future."
    }}

    Thought:
    {text}

    """

    response = get_reply(prompt)

    print(response)

    parsed = parse_llm_response(response)

    severity = calculate_severity(parsed["distortions"])

    return Reflection(
        distortions=parsed["distortions"],
        severity=severity,
        explanation=parsed["explanation"],
        reframe=parsed["reframe"]
    )