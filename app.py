import os
from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnableSequence

load_dotenv()

api_key = os.getenv("GOOGLE_API_KEY")
if not api_key:
    raise ValueError("GOOGLE_API_KEY not found in .env file")

prompt = ChatPromptTemplate.from_template(
    "Explain {topic} in about 50 words."
)

model = ChatGoogleGenerativeAI(
    model="gemini-2.5-flash",
    temperature=0.2
)

# parse model output
parser = StrOutputParser()

# prompt → model → text parser
explanation_chain = RunnableSequence(
    prompt,
    model,
    parser
)

if __name__ == "__main__":
    topic = "What is LangChain?"
    print(f"Generating result for : {topic}\n")

    try:
        result = explanation_chain.invoke({"topic": topic})
        print("Response:\n")
        print(result)
    except Exception as err:
        print("An error occurred while generating the response:")
        print(err)
