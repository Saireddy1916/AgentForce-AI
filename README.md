# ⚡ AgentForce AI

### Autonomous Multi-Agent Business Intelligence System

AgentForce AI is an enterprise-inspired Agentic AI application
that transforms structured business data into actionable insights
using specialized agents, conditional orchestration and automated
quality validation.

## Business Problem

Organizations spend significant time manually analyzing sales,
inventory and customer information.

AgentForce AI automates business analysis, strategic planning
and report generation through a coordinated multi-agent workflow.

## Key Features

- Five specialized business intelligence agents
- LangGraph multi-agent orchestration
- Azure OpenAI integration
- Automated business data analysis
- Conditional decision-making
- Shared agent state
- Automatic replanning and feedback loops
- Structured quality evaluation
- Bounded retry mechanisms
- Human review fallback
- Interactive business analytics dashboard
- Downloadable business reports
- Automated testing

## System Architecture

```mermaid
graph TD
    A[User Request] --> B[Supervisor Agent]
    B --> C[Research Agent]
    C --> D[Planning Agent]
    D --> E[Execution Agent]
    E --> F[Quality Agent]
    F -->|Approved| G[Final Report]
    F -->|Rejected| D
    F -->|Maximum Attempts| H[Human Review Required]
```

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Core development |
| Azure OpenAI | AI intelligence |
| LangChain | LLM integration |
| LangGraph | Agent orchestration |
| Pandas | Business analytics |
| Pydantic | Structured validation |
| Streamlit | Interactive dashboard |
| Pytest | Automated testing |
| UV | Dependency management |
| GitHub | Version control |

## Sample Datasets

The application uses 65 synthetic business records.

- Sales: 30 records
- Customers: 20 records
- Inventory: 15 records

## Project Structure

```text
AgentForce-AI/
├── data/
│   ├── sales.csv
│   ├── customers.csv
│   └── inventory.csv
├── src/
│   ├── __init__.py
│   ├── llm.py
│   ├── agents.py
│   └── workflow.py
├── tests/
│   └── test_agents.py
├── .streamlit/
│   └── config.toml
├── app.py
├── .env.example
├── .gitignore
├── pyproject.toml
├── uv.lock
└── README.md
```

## Installation

```bash
uv sync
```

Create a .env file using .env.example and configure
your Azure OpenAI credentials.

## Run Application

```bash
uv run streamlit run app.py
```

## Run Tests

```bash
uv run python -m pytest tests -v
```

## Example Business Questions

- Analyze complete business performance.
- Identify low-stock products.
- Identify customers at risk.
- Analyze revenue and profitability.
- Generate a monthly business report.
- Recommend business improvement strategies.

## AI Engineering Concepts

- Agentic AI
- Multi-Agent Systems
- Agent Orchestration
- Tool Integration
- Conditional Routing
- Structured Outputs
- Self-Correction
- Feedback Loops
- Business Intelligence
- Automated Evaluation

## Security

- Environment-based credential management
- API keys excluded from version control
- Synthetic business datasets
- Bounded agent execution
- Unapproved reports flagged for human review

## Current Limitations

This application is a portfolio MVP using synthetic data.
AI-generated reports require appropriate verification.

## Future Enhancements

- MCP integration
- A2A communication
- Persistent agent memory
- PostgreSQL integration
- Interactive human approval
- Role-based authentication
- LLM observability
- Docker containerization
- Azure cloud deployment
- CI/CD automation

## Author

Agentic AI & Generative AI Engineering Portfolio Project