from groq import Groq
import os
import json
import re

# --------------------------------------------------
# INIT GROQ CLIENT
# --------------------------------------------------
GROQ_API_KEY = os.getenv("GROQ_API_KEY")
client = Groq(api_key=GROQ_API_KEY)


# --------------------------------------------------
# FORMAT SOURCES
# --------------------------------------------------
def format_sources(retrieved):
    text = ""
    for sec in ["patents", "research", "ecommerce"]:
        text += f"\n--- {sec.upper()} ---\n"
        for item in retrieved.get(sec, [])[:10]:
            text += f"- {item.get('title', '')}\n"
    return text


# --------------------------------------------------
# SAFE JSON EXTRACTOR
# --------------------------------------------------
def extract_json(raw_text):
    """
    Extract JSON safely from LLM response
    """
    try:
        raw_text = raw_text.strip()
        raw_text = raw_text.replace("```json", "").replace("```", "")

        match = re.search(r"\{.*\}", raw_text, re.DOTALL)
        if match:
            return json.loads(match.group())

        return json.loads(raw_text)

    except Exception:
        return None


# --------------------------------------------------
# DEFAULT FALLBACK RESPONSE
# --------------------------------------------------
def fallback_response():
    return {
        "innovation_score": 50,
        "confidence": 50,
        "novelty": "Medium",
        "similarity_level": "Medium",
        "existing_companies": [],
        "matched_tech": [],
        "missing_tech": [],
        "citations": [],
        "summary": {
            "Novelty Assessment": [
                "Unable to fully analyze novelty due to parsing issue.",
                "Please retry analysis with clearer innovation description.",
                "No reliable similarity benchmark generated.",
                "Fallback assessment applied."
            ],
            "Novelty Justification": [
                "Structured AI response parsing failed.",
                "Retrieved sources could not be interpreted fully.",
                "Exact overlap determination unavailable.",
                "Manual review recommended."
            ],
            "Improvement Opportunities": [
                "Provide more technical details.",
                "Specify algorithms or architecture used.",
                "Clarify unique innovation differentiators.",
                "Add implementation methodology."
            ],
            "Strategic Recommendations": [
                "Retry analysis after refining input.",
                "Review retrieved patent matches manually.",
                "Validate technical uniqueness before filing patent.",
                "Strengthen product specification clarity."
            ]
        }
    }


# --------------------------------------------------
# MAIN AI ANALYSIS
# --------------------------------------------------
def analyze_innovation(title, category, description, retrieved_data):

    sources = format_sources(retrieved_data)

    prompt = f"""
You are an Enterprise Cognitive Innovation Intelligence Engine used by:
- Patent Analysts
- R&D Innovation Boards
- Startup Incubators
- Deep Tech Investors
- Product Strategy Teams

Your role is to perform advanced explainable innovation benchmarking.

---------------------------------------------------
INNOVATION INPUT
---------------------------------------------------
Title:
{title}

Category:
{category}

Description:
{description}

---------------------------------------------------
RETRIEVED MARKET INTELLIGENCE
---------------------------------------------------
{sources}

---------------------------------------------------
TASK
---------------------------------------------------

Analyze this innovation and return ONLY VALID JSON.

STRICT JSON FORMAT:

{{
  "innovation_score": 0-100,
  "confidence": 0-100,
  "novelty": "High/Medium/Low",
  "similarity_level": "High/Medium/Low",
  "existing_companies": ["company1", "company2"],
  "matched_tech": ["tech1", "tech2"],
  "missing_tech": ["tech1", "tech2"],
  "citations": ["citation1", "citation2"],
  "summary": {{
    "Novelty Assessment": [
      "point1",
      "point2",
      "point3",
      "point4"
    ],
    "Novelty Justification": [
      "point1",
      "point2",
      "point3",
      "point4"
    ],
    "Improvement Opportunities": [
      "point1",
      "point2",
      "point3",
      "point4"
    ],
    "Strategic Recommendations": [
      "point1",
      "point2",
      "point3",
      "point4"
    ]
  }}
}}

IMPORTANT:
- Return JSON only
- No markdown
- No explanation outside JSON
- Ensure valid parsable JSON
"""

    try:
        res = client.chat.completions.create(
            model="llama-3.3-70b-versatile",
            messages=[{"role": "user", "content": prompt}],
            temperature=0.2,
            max_tokens=1200
        )

        content = res.choices[0].message.content.strip()

        parsed = extract_json(content)

        if parsed:
            return parsed
        else:
            return fallback_response()

    except Exception as e:
        error_data = fallback_response()
        error_data["error"] = str(e)
        return error_data