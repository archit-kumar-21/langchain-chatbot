from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import ChatPromptTemplate
import sys

load_dotenv()

llm = ChatGoogleGenerativeAI(
    model = 'gemini-2.0-flash',
    temperature = 0.2
)

prompt = ChatPromptTemplate.from_template(
      """
    You are an experienced programming instructor.

    Explain the following code in a way that a beginner can understand.

    Code:
    ```{code}```

    Your explanation should include:
    1. The overall purpose of the code.
    2. A step-by-step explanation of how it works.
    3. The role of important variables and functions.
    4. The expected output (if applicable).
    5. Any beginner-friendly tips or common mistakes to avoid.

    Keep the explanation simple, clear, and concise.
    """
)

chain = prompt | llm


print("Paste your code below.")
print("When finished, press Ctrl+Z then Enter (Windows)")
print("Or Ctrl+D (Mac/Linux)\n")

code = sys.stdin.read().strip()
if not code:
    print("No code was provided.")
    exit()

response = chain.invoke({
    'code': code
})

print("\nExplaining . . . \n",response.content)