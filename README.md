# Cooking AI Agent

This is an interactive console AI agent application for cooking assistance, powered by GitHub Models and the Microsoft Agent Framework.

## Features

- **Recipe Search**: Ask for any recipe, and the agent will generate a detailed guide.
- **Ingredient Extraction**: Paste a recipe text, and the agent will extract a clean list of ingredients.
- **Price Check**: The agent can check prices for common ingredients (mock data).
- **Interactive Console**: Chat with the agent in a continuous session.

## Prerequisites

- Python 3.10 or higher
- A GitHub account and a Personal Access Token (PAT)

## Setup

1.  **Clone or navigate to the project directory.**

2.  **Create a virtual environment (optional but recommended):**
    ```bash
    python -m venv venv
    source venv/bin/activate  # On Windows: venv\Scripts\activate
    ```

3.  **Install dependencies:**
    
    > **Note**: The Microsoft Agent Framework is currently in preview, so the `--pre` flag is required.
    
    ```bash
    pip install -r requirements.txt --pre
    ```

4.  **Configure Environment Variables:**
    - Copy `.env.example` to `.env`:
      ```bash
      cp .env.example .env
      ```
    - Open `.env` and paste your GitHub Personal Access Token (PAT) as `GITHUB_TOKEN`.
    - You can generate a token [here](https://github.com/settings/tokens).

## Usage

Run the application:

```bash
python app.py
```

## Example Interaction

```text
You: Can you give me a recipe for carbonara?
ChefBot: ... (provides recipe) ...

You: How much do eggs cost?
ChefBot: The average price of eggs is $4.00/dozen.
```

## Models

This app uses `gpt-4o` hosted on GitHub Models. You can change the model in `app.py` if needed.
