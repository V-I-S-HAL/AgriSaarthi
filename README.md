# AgriSaarthi AI — Phase 1

A multilingual agricultural assistant that answers questions in English and Tamil using retrieved agricultural evidence and weather context. Ollama is used as the local LLM runtime. The system uses two Java/Spring Boot microservices communicating over REST.

## Phase 1 features
- English and Tamil chat interface
- Language identification and agricultural intent classification
- RAG over curated official agricultural guidance
- Weather API integration
- Ollama-grounded response generation
- Source references displayed with responses
- PostgreSQL persistence for interactions and source links
- Two Spring Boot microservices with REST communication

## Architecture
- `frontend/`: React + Tailwind CSS
- `ai-query-service/`: Java 21 / Spring Boot, suggested port 8081
- `agri-knowledge-service/`: Java 21 / Spring Boot, suggested port 8082
- PostgreSQL + pgvector: application data, document chunks and embeddings
- Ollama: locally hosted LLM
- Agricultural documents: curated official guidance with source metadata
- Open-Meteo: weather context

## Information sources
1. Official agricultural publications, including relevant ICAR guidance: https://icar.org.in/
2. Open-Meteo weather API: https://open-meteo.com/
3. Optional future source: Agmarknet, after access and data freshness are verified: https://agmarknet.gov.in/

Only claim a source is integrated when the application actually retrieves its data. Keep source title, URL, publisher/provider, retrieval time, and relevant excerpt/fields.

## Prerequisites
- Java 21
- Maven or the build tool selected for the services
- Node.js LTS and npm
- PostgreSQL; pgvector extension if vector search is enabled
- Ollama installed and running
- A multilingual model tested for Tamil output
- Network access for the selected weather API

## Configuration
Create local environment variables or an untracked `.env` file. Never commit API keys or credentials.

Suggested configuration:
- `SPRING_DATASOURCE_URL`
- `SPRING_DATASOURCE_USERNAME`
- `SPRING_DATASOURCE_PASSWORD`
- `OLLAMA_BASE_URL` (commonly a local Ollama endpoint)
- `OLLAMA_MODEL` (model name chosen after Tamil and hardware testing)
- `WEATHER_API_BASE_URL`
- `AI_QUERY_SERVICE_URL`
- `AGRI_KNOWLEDGE_SERVICE_URL`

Keep a `.env.example` with placeholders only. Exact property names depend on the implementation.

## Suggested local run order
1. Start PostgreSQL and apply schema migrations.
2. Start Ollama and verify the selected model responds to a Tamil prompt.
3. Start `agri-knowledge-service` on port 8082.
4. Test the knowledge search and weather endpoints.
5. Start `ai-query-service` on port 8081.
6. Test `POST /api/assistant/query`.
7. Start the React frontend and configure its API base URL.
8. Submit one English and one Tamil query; verify citations and database persistence.

## API contracts (proposed)
### `POST /api/assistant/query`
Example request:
```json
{
  "query": "Which crop should I consider for low rainfall?",
  "preferredLanguage": "en",
  "location": "Vellore, Tamil Nadu"
}
```
The response should include `answer`, `detectedLanguage`, `responseLanguage`, `intent`, `needsMoreInformation`, `conversationId`, and `sources`.

### `POST /api/knowledge/search`
Accepts query, language, intent, optional location/crop, and bounded `topK`. Returns relevant passages with source metadata.

### `GET /api/weather`
Accepts validated location coordinates or a documented location identifier. Returns provider data with units, forecast period and retrieval timestamp.

## RAG requirements
- Store source metadata alongside each chunk.
- Use retrieved evidence in the prompt; do not send only the user question to the LLM.
- Attach citations from trusted retrieval metadata rather than asking the LLM to invent URLs.
- If evidence is insufficient, conflicting or stale, state the limitation and ask a follow-up.
- Never invent rainfall, prices, eligibility criteria or pesticide dosages.

## Validation
See `03_Test_Plan_and_Demo_Script.docx` for the full test matrix. Minimum evidence:
- English and Tamil end-to-end requests
- Two real information sources
- Inter-service REST call
- Source citations displayed
- PostgreSQL persistence
- Screenshot/API/log evidence

## Limitations to document
- Exact crop suitability requires reliable location, soil, season, irrigation and local guidance.
- Weather forecasts are not the same as historical or seasonal rainfall.
- Tamil quality and response latency depend on the selected Ollama model and available hardware.
- Government-scheme eligibility and market-price data should not be claimed until authoritative, current integrations are implemented.

## References
- ICAR: https://icar.org.in/
- Open-Meteo: https://open-meteo.com/
- Ollama: https://ollama.com/
- Spring Boot: https://spring.io/projects/spring-boot
- Spring AI: https://spring.io/projects/spring-ai
- PostgreSQL: https://www.postgresql.org/
- pgvector: https://github.com/pgvector/pgvector
