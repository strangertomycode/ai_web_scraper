from langchain_ollama import OllamaLLM
from langchain_core.prompts import ChatPromptTemplate

template = (
    "You are tasked with extracting specific information from the following text content: {dom_content}. "
    "This content may contain various details, but I need you to focus solely on the information described in {parse_description}."
    "Your instructions are as follows:\n\n"
    "1. **Extract Information:** Focus only on the details that directly match the provided description: {parse_description}."
    "2. **No Extra Content:** Ensure that your response includes no additional comments, explanations, or context."
    "3. **Empty Response:** If there is no information that matches the description, return an empty string ('')."
    "4. **Direct Data Only:** Your output must contain only the requested data, with no additional text or formatting."
    "The outcome I want here is a clear and concise response that contains:\n\n"
    "• Only the extracted information that matches {parse_description}."
    "• An empty string ('') if no information is found."
    "This will allow us to efficiently gather the specific details we need from the content without any unnecessary information."
)

model = OllamaLLM(model="gemma3")


def parse_with_ollama(dom_chunks, parse_description):
    prompt = ChatPromptTemplate.from_template(template)
    chain = prompt | model

    parsed_results = []

    for i, chunk in enumerate(dom_chunks, start=1):
        response = chain.invoke(
            {
                "dom_content": chunk,
                "parse_description": parse_description,
            }
        )
        print(f"Parsed batch {i} of {len(dom_chunks)}")
        parsed_results.append(response)

    return "\n".join(parsed_results)
