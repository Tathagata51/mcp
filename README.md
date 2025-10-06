Objective: Implement More than one mcv servers using FastAPI under same URI.

Used: FastMCP 2.0, FastAPI

Transport: Streamable HTTP

Endpoints in Client end:

"db-mcp-moc": {
			"url": "http://localhost:10000/docs/mcp",
			"type": "http"
		},
"email-mcp-mok": {
			"url": "http://localhost:10000/email/mcp",
			"type": "http"
	  }
