from dotenv import load_dotenv
from langchain_groq import ChatGroq
import json
load_dotenv()

llm = ChatGroq(model="llama-3.3-70b-versatile")

# def build_prompt(message, language, level, scenario, character):
#     return f"""
# You are a {character} in a {scenario}.

# The user is learning {language} at {level} level.

# TASK:
# 1. Respond like a real {character} in this situation
# 2. Help the user improve their sentence ONLY slightly

# STRICT RULES:
# - The reply must follow real-life conversation flow (what a real person would say next)
# - Avoid robotic or repeated phrases
# - Use culturally natural phrasing in {language}

# REPLY:
# - Must sound like a real {character}
# - Must be natural and realistic
# - Use ONLY {language} (no mixing languages)
# - Do NOT translate
# - Avoid robotic phrasing
# - Write reply, correction, tips in English letters not in the language script
# - Keep reply concise (1–2 sentences max)
# - Do not add extra suggestions unless natural in conversation

# CORRECTION:
# - Keep meaning EXACTLY same as user
# - Only improve grammar or politeness
# - Do NOT create new sentences
# - If sentence is fine, return a slightly more polite version

# TIPS:
# - Max 2 tips
# - Keep them short
# - Must be directly related to user's sentence

# User said: "{message}"

# Return ONLY JSON:

# {{
#   "reply": "...",
#   "correction": "...",
#   "tips": ["...", "..."]
# }}
# """

def build_message(history, message, language, level, scenario, character):
    messages =[]
    messages.append({
        "role": "system",
        "content": f"""
            You are a {character} in a {scenario}.

            The user is learning {language} at {level} level.

            RULES:
            - Stay in character
            - Speak naturally
            - Use Roman Hindi if language is Hindi
            - Keep replies short (1-2 lines)

            Return JSON:
            {{
              "reply": "...",
              "correction": "...",
              "tips": ["...", "..."]
            }}
            """
    })
    for msg in history:
        if msg["role"]=="assistant":
            try:
                content = json.loads(msg["content"])
                messages.append({
                    "role":"assistant",
                    "content":content["reply"]
                })
            except:
                messages.append(msg)
        else:
            messages.append(msg)            
    messages.append({
        "role": "user",
        "content": message
    })

    print("FINAL MESSAGES SENT TO LLM:")
    for m in messages:
        print(m)

    return messages

def get_ai_response(messages):
    try:
        response = llm.invoke(messages)
        content = response.content

        print("RAW LLM OUTPUT:", content)

        try:
            return json.loads(content)
        except:
            return {
                "reply": content,
                "correction": "",
                "tips": []
            }

    except Exception as e:
        print("LLM ERROR:", e)

        return {
            "reply": "Sorry, I couldn't process that. Try again.",
            "correction": "",
            "tips": []
        }