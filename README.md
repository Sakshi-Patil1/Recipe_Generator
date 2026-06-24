# AI Recipe Generator System

## Description

AI Recipe Recommendation System is a Generative AI-based application that suggests recipes using ingredients provided by the user. The system generates multiple recipe options, validates them to avoid unrealistic suggestions, allows the user to choose a recipe, and then generates short cooking steps. Generated recipes are stored in a local SQLite database for future reference.

---

## Features

- Accepts user-provided ingredients
- Generates multiple recipe suggestions
- Validates recipe recommendations
- Generates short and practical recipe steps
- Stores generated recipes in SQLite database
- Uses Ollama and Llama 3 for AI-powered recipe generation
- Runs completely on a local machine

---

## Technologies Used

- Python
- Ollama
- Llama 3
- SQLite
- Prompt Engineering

---

## Project Structure

```text
AI_Recipe_Recommendation_System/
│
├── main.py
├── recipe_generator.py
├── database.py
├── requirements.txt
├── README.md
├── .gitignore
└── recipes.db
```

---

## Installation

### Install Dependencies

```bash
pip install -r requirements.txt
```

### Install Ollama

Download and install Ollama from:

https://ollama.com

### Pull Llama 3 Model

```bash
ollama pull llama3
```

---

## Run the Project

```bash
python main.py
```

---

## Example

### User Input

```text
egg,bread,milk
```

### Generated Recipe

```text
Recipe Name:
French Toast

Additional Ingredients Needed:
None

Steps:
1. Beat egg and milk together.
2. Dip bread slices in the mixture.
3. Cook on a pan until golden brown.
4. Serve hot.
```

---

## Database

The application automatically stores:

- User ingredients
- Selected recipe
- Generated recipe details

Data is stored locally in SQLite database.

---

## Learning Outcomes

- Generative AI Integration
- Prompt Engineering
- SQLite Database Operations
- Python Development
- AI Response Validation
- Local LLM Deployment

---

## Future Enhancements

- Streamlit Web Interface
- Recipe Search History
- Recipe Images
- Voice Input Support
- Nutritional Information
- User Authentication

---

## Author

Sakshi Patil