# Task 3: AI Development Toolchain & Workflow

This directory contains the documentation and workflow maps illustrating the complete AI development pipeline, detailing how data flows through an application and how the developer interacts with the toolchain (IDE, CLI, and APIs).

---

## 1. AI Application Data Flow (User System)
This workflow defines how data is processed within the application at runtime:
* **User Input**: The user initiates a query via the application interface.
* **IDE / Application Logic**: The application constructs and formats the prompt string.
* **API Call**: The prompt is securely transmitted to the model via an API endpoint using an API Key.
* **LLM Processing**: The foundation model (Gemini) processes the text and generates a response.
* **Response Delivery**: The application receives a structured JSON response and renders the data cleanly for the end-user.

---

## 2. Developer Workflow & Git Deployment (Dev System)
This workflow represents the development lifecycle and security checks managed by the developer:
* **IDE (VS Code)**: Used for writing the application code, designing prompts, and managing environment configurations (e.g., `.env`).
* **CLI (Terminal)**: Used for executing local test scripts to ensure the pipeline runs without errors.
* **Version Control & Security**: 
  * Conditional checks ensure that sensitive credentials (like the API Key inside `.env`) are never pushed to a public repository.
  * If the repository is verified as **Private**, changes are committed and pushed safely.
  * If the repository is **Public**, the `.env` file is explicitly added to `.gitignore` before deployment.
* **Deployment**: The developer uses the CLI to execute `git push` to sync the local codebase with GitHub and adds project collaborators.