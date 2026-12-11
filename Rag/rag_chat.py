

import os
from dotenv import load_dotenv

from langchain_google_genai import ChatGoogleGenerativeAI
from simility_search_engine import search_hr_policy


# --------------------------------
# 1. GEMINI API KEY
# --------------------------------

load_dotenv()

api_key = os.getenv("GOOGLE_API_KEY")

if not api_key:
    raise ValueError("GOOGLE_API_KEY is missing. Please add it to your .env file.")


# --------------------------------
# 2. INITIALIZE GEMINI
# --------------------------------

llm = ChatGoogleGenerativeAI(
    model="gemini-3.5-flash-lite",
    temperature=0,
    google_api_key=api_key
)


# --------------------------------
# 3. ASK HR QUESTION
# --------------------------------

def ask_hr_question(question):

    print("\nSearching HR Policy Documents...")

    try:

        # Retrieve relevant documents
        results = search_hr_policy(question)

        if not results:
            print("\nNo relevant HR Policy documents found.")
            return

        # Prepare context
        context = "\n\n".join(
            (result.payload or {}).get("page_content", "")
            for result in results
            if (result.payload or {}).get("page_content")
        )

        if not context.strip():
            print("\nNo relevant policy context found.")
            return

        # Create prompt
        prompt = f"""
You are an HR Policy Assistant.

Answer the user's question ONLY using the
information provided in the HR Policy context.

IMPORTANT RULES:

1. Read all retrieved documents carefully.
2. If the answer is present in the context,
   provide the answer clearly.
3. Do not say information is unavailable
   if the context contains the answer.
4. Do not use outside knowledge.
5. Do not invent policy information.
6. Mention the relevant policy details.
7. If the answer is not present, clearly
   say it is not available in the documents.

HR POLICY CONTEXT:

{context}

USER QUESTION:

{question}

ANSWER:
"""

        # Generate answer
        print("\nGenerating answer using Gemini...")

        response = llm.invoke(prompt)

        print("\n========== HR POLICY ANSWER ==========\n")

        answer = response.content

        if isinstance(answer, list):

            for item in answer:

                if isinstance(item, dict) and item.get("type") == "text":
                    print(item["text"])

        else:
            print(answer)

        print("\n======================================")

    except Exception as e:

        print("\nGemini API Error:", str(e))


# --------------------------------
# 4. MAIN PROGRAM
# --------------------------------

if __name__ == "__main__":

    print("\n================================")
    print("       HR POLICY CHATBOT")
    print("================================")

    while True:

        question = input(
            "\nEnter your HR Policy question (type exit to stop): "
        )

        if question.lower().strip() in ["exit", "quit", "bye"]:
            print("\nThank you for using HR Policy Chatbot!")
            break

        if not question.strip():
            print("\nPlease enter a valid question.")
            continue

        ask_hr_question(question)
