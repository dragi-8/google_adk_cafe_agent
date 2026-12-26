# Cafe Agent

A small cafe-ordering assistant built with Google ADK. It can remember a diner's preferences during a conversation, add menu items to a cart, and share the cafe's current special.

## What it can do

- Save a diner's name and dietary preference in the ADK session state.
- Add menu items to the current order and calculate the running total.
- Return the configured special: **shawarma with free cold coffee**.

## Menu

| Item | Price |
| --- | ---: |
| Aloo roll | 120 |
| Veg sandwich | 90 |
| Shawarma | 100 |
| Chicken roll | 150 |
| Chicken sandwich | 100 |
| Cold coffee | 80 |

The code does not specify a currency, so confirm or set one before showing these prices to customers.

## Run it locally

The agent package is in the inner `cafe_agent` directory. From this project's parent folder (the folder containing the outer `cafe_agent` directory):

1. Install the packages if they are not already installed:

   ```powershell
   python -m pip install google-adk litellm
   ```

2. Make sure `cafe_agent\.env` exists beside `agent.py` and contains your DeepSeek API key:

   ```text
   DEEPSEEK_API_KEY=your-api-key
   ```

   Keep the real key private. The `.env` file is ignored by Git and should never be committed.

3. Start the ADK web interface from the project parent folder:

   ```powershell
   cd path\to\google-adk\cafe_agent
   adk web
   ```

   Open the local URL printed in the terminal and choose `cafe_agent` as the agent.

Some prompts to try:

- "Hi, my name is Sara and I prefer vegetarian food."
- "What's today's special?"
- "Add a veg sandwich and an aloo roll to my order."

The cart and saved preferences use ADK session state, so start a new conversation to try a fresh session.

## Project layout

```text
cafe_agent/
|-- README.md
|-- .gitignore
`-- cafe_agent/
    |-- __init__.py
    |-- agent.py
    |-- .gitignore
    `-- .env             # local API key; do not commit
```

## Push this folder to Git

Git stages files, not folders. From the repository root, stage this project folder and review the list before committing:

```powershell
git add cafe_agent/
git status --short
```

Confirm that no `.env` file or API key appears in the staged changes, then commit and push:

```powershell
git commit -m "Add cafe agent"
git push
```
