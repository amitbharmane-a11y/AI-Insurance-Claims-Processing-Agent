from pypdf import PdfReader
from langchain_groq import ChatGroq
from langchain.schema import HumanMessage, SystemMessage
from dotenv import load_dotenv
from prompts import SYSTEM_PROMPT

import json
import re

load_dotenv()

# Groq LLM
llm = ChatGroq(
    model="llama-3.1-8b-instant",
    temperature=0
)


# Extract text from PDF
def extract_text_from_pdf(pdf_path):

    reader = PdfReader(pdf_path)

    text = ""

    for page in reader.pages:

        extracted = page.extract_text()

        if extracted:
            text += extracted + "\n"

    return text


# Extract structured claim fields
def extract_fields(text):

    messages = [
        SystemMessage(content=SYSTEM_PROMPT),
        HumanMessage(
            content=f"""
Extract insurance claim fields from the following document.

DOCUMENT:
{text}
"""
        )
    ]

    response = llm.invoke(messages)

    content = response.content

    try:

        # Remove markdown code blocks
        cleaned = re.sub(r"```json|```", "", content).strip()

        # Extract only JSON
        json_match = re.search(r"\{.*\}", cleaned, re.DOTALL)

        if json_match:
            cleaned = json_match.group()

        parsed_json = json.loads(cleaned)

        return parsed_json

    except Exception as e:

        return {
            "error": "Invalid JSON from model",
            "raw_output": content,
            "exception": str(e)
        }
