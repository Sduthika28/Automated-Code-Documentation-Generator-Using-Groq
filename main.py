import os
from phi.agent import Agent, RunResponse
from phi.model.groq import Groq
import fitz  


api_key = "Place_your_api_key_here"  
os.environ["PHI_API_KEY"] = api_key


agent = Agent(
    model=Groq(id="llama3-groq-70b-8192-tool-use-preview"),
)


def extract_sections_from_pdf(pdf_path):
    doc = fitz.open(pdf_path)
    text = ""
    for page in doc:
        text += page.get_text()
    return text


def generate_documentation(code, pdf_structure):
    prompt = f"""
You are an expert technical writer.

Below is a code snippet. Based on the provided document structure (from a sample PDF), generate a professional software documentation in Markdown format.

### Code:
{code}

### Document Structure:
{pdf_structure}
"""
    run: RunResponse = agent.run(prompt)
    return run.content


def save_as_md(content, filename="generated_doc.md"):
    with open(filename, "w", encoding="utf-8") as f:
        f.write(content)
    print(f"[✔] Documentation saved to {filename}")


def main():
    pdf_path = "TaskSheet.pdf"
    code_path = "code.py"

    if not os.path.exists(pdf_path) or not os.path.exists(code_path):
        print("[✘] Please make sure 'sample.pdf' and 'sample_code.py' exist in the current folder.")
        return

    pdf_structure = extract_sections_from_pdf(pdf_path)
    with open(code_path, "r") as f:
        code = f.read()

    print("[...] Generating documentation...")
    md_content = generate_documentation(code, pdf_structure)
    save_as_md(md_content)

if __name__ == "__main__":
    main()
