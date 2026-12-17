 RecallIQ – AI Business Memory Assistant

An AI assistant that remembers what matters.**

RecallIQ is an AI-powered business memory assistant designed to help businesses save customer information, retrieve previous interactions and generate contextual answers using long-term AI memory.

Built as part of **Hack with Hyderabad 4.0**.

 Live Demo

[Open RecallIQ](https://recalliq.streamlit.app/)

Problem Statement:

Businesses interact with multiple customers every day. Remembering customer preferences, purchase history and previous conversations can be difficult.

Important information may be forgotten, and employees may need to ask customers the same questions again.

RecallIQ addresses this challenge by providing a system to store and retrieve customer information using AI-powered memory.

 Key Features:

 1. Business Dashboard
- View customer follow-up information.
- Monitor pending and completed tasks.
- Track business activities.

 2. Customer Memory
- Save customer preferences.
- Store purchase history.
- Record sales conversations and business information.

3. Customer Profiles
- Search customers by name.
- View saved customer records.
- Access previous interactions.

4. Ask RecallIQ
- Ask questions using natural language.
- Retrieve relevant customer memories.
- Generate AI-powered responses using retrieved context.

 Technology Stack

| Technology | Purpose |
|---|---|
| Python | Application logic |
| Streamlit | User interface |
| Hindsight Cloud | Long-term memory storage and retrieval |
| Groq | AI response generation |
| Supabase | Persistent customer records |

 How It Works

1. A user enters customer information.
2. RecallIQ stores relevant memories using Hindsight.
3. Structured customer records are maintained in Supabase.
4. A user asks a question about a customer.
5. Relevant memories are retrieved.
6. Groq generates a contextual answer using the retrieved information.

Example Use Case

A customer named Rahul wants to purchase a laptop.

His preferences include:
- 16GB RAM
- 512GB SSD
- Lightweight design
- Good battery life
- Budget of ₹60,000

After saving this information, a user can ask:

"What laptop specifications does Rahul prefer?"

RecallIQ retrieves the relevant saved information and generates an answer.

 Project Structure:


RecallIQ/
│
├── app.py
├── ai_engine.py
├── database.py
├── memory.py
├── requirements.txt
└── README.md
```

Environment Variables

Configure the following secrets before running the application:

- `GROQ_API_KEY`
- `HINDSIGHT_API_KEY`
- `HINDSIGHT_BASE_URL`
- `HINDSIGHT_BANK_ID`
- `SUPABASE_URL`
- `SUPABASE_SERVICE_ROLE_KEY`

Never commit API keys or private credentials to GitHub.
Run Locally

Clone the repository:

```bash
git clone https://github.com/25A31A4309/RecallIQ.git
cd RecallIQ
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Configure your environment variables, then run:

```bash
streamlit run app.py
```

Project Goal

Our goal is to explore how long-term AI memory can improve customer interactions and help businesses make better use of previously saved information.

 Acknowledgements

- Hindsight by Vectorize
- Groq
- Supabase
- Streamlit

---

**RecallIQ – An AI assistant that remembers what matters.**
