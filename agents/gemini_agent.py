import os
from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain.prompts import PromptTemplate
from langchain.chains import LLMChain

load_dotenv()

# Initialize Gemini LLM
llm = ChatGoogleGenerativeAI(
    model="gemini-2.0-flash",
    google_api_key=os.getenv("GOOGLE_API_KEY"),
    temperature=0.3
)

# Define Prompt Template
prompt_template = PromptTemplate(
    input_variables=['Test  ID ', 'Module', 'Descripition ', 'Steps ', 'Data input', 'Expected Result '],
    template="""
You are an expert Selenium tester. Generate a Python Selenium script using the details below.

Test ID: {test_id}
Module: {module}
Description: {description}
Steps: {steps}
Input Data: {datainput}
Expected Result: {expected_result}

Requirements:
- Use Python and Selenium.
- Include comments for clarity.
- Use standard locators like XPATH, ID, or Name.
- Include assertions to verify expected results.
- Catch exceptions with try-except.
- On failure, save a screenshot to: `reports/screenshots/test_<test_id>.png`.
- Log 'Test Passed' or 'Test Failed' clearly using `print()`.
- Close the browser in all cases.

Output only the complete Python code without explanations.
"""
)

# Define LangChain chain
script_chain = LLMChain(llm=llm, prompt=prompt_template)

# Function to run the agent
def generate_test_script(test_case: dict) -> str:
    raw_script = script_chain.run({
        "test_id": test_case["Test  ID "],
        "module": test_case["Module"],
        "description": test_case["Descripition "],
        "steps": test_case["Steps "],
        "datainput": test_case["Data input"],
        "expected_result": test_case["Expected Result "]
    })
    # Remove code block markers if present
    cleaned_script = raw_script.strip()
    if cleaned_script.startswith("```python"):
        cleaned_script = cleaned_script[len("```python"):].lstrip()
    if cleaned_script.endswith("```"):
        cleaned_script = cleaned_script[:-3].rstrip()
    return cleaned_script


