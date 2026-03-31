# Animal MCP Agent

## Run Instructions

### 1. Install dependencies
pip install -r requirements.txt

### 2. Run MCP Server
python mcp_server.py

### 3. Run Agent (new terminal)
python agent.py

### 4. Test
Use curl or Postman:
POST http://localhost:8080/ask
Body:
{"question": "Tell me about lion"}
