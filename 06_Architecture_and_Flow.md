# AgriSaarthi AI — Architecture and Flow

## Architecture
Farmer (English/Tamil)
    |
    v
React + Tailwind chat UI
    |
    | POST /api/assistant/query
    v
AI Query Service (Java 21 + Spring Boot, :8081)
    |-- language identification / preferred-language handling
    |-- agricultural intent classification
    |-- context extraction (location, crop, season, soil if provided)
    |-- REST call
    v
Agricultural Knowledge Service (Java 21 + Spring Boot, :8082)
    |-- RAG retrieval from official agricultural documents
    |-- Open-Meteo weather retrieval when relevant
    |-- source metadata, excerpts, retrieval timestamps
    |
    v
Evidence response returned to AI Query Service
    |
    v
Grounded prompt -> Ollama local model
    |
    v
Answer + exact source references
    |
    +--> PostgreSQL: messages, conversations, source mappings
    |
    v
React UI displays answer, sources, missing-information notice

## End-to-end request sequence
1. Farmer submits question and selects English or Tamil.
2. Frontend sends query, preferred language and any known context.
3. AI Query Service validates request and classifies intent.
4. It calls Knowledge Service through REST.
5. Knowledge Service retrieves relevant official document chunks and, where relevant, current weather data.
6. Knowledge Service returns evidence plus provenance metadata.
7. AI Query Service builds a prompt that requires evidence-based answering in the preferred language.
8. Ollama generates the answer.
9. Backend attaches citations from retrieved metadata; it does not trust the LLM to invent links.
10. Interaction and source associations are saved to PostgreSQL.
11. Frontend displays the response and source references.

## Suggested repository layout
agrisaathi-ai/
  frontend/
  ai-query-service/
  agri-knowledge-service/
  docs/
    01_Project_Proposal_and_Technical_Design.docx
    02_Implementation_Roadmap_Modules_and_API_Contracts.docx
    03_Test_Plan_and_Demo_Script.docx
    04_README.md
    05_Submission_Checklist.docx
    06_Architecture_and_Flow.md
  scripts/
  .env.example
  README.md
