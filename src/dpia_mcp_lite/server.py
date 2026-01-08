"""
DPIA MCP Lite Server - Lightweight DPIA Code Assessment.

A Model Context Protocol server for Data Protection Impact Assessment
without ML dependencies. Uses pattern matching and static knowledge.
"""

import asyncio
import logging
import os
from datetime import datetime
from typing import Any

from mcp.server import Server
from mcp.server.stdio import stdio_server
from mcp.types import (
    Resource,
    Tool,
    TextContent,
    Prompt,
    PromptArgument,
    GetPromptResult,
    PromptMessage,
)
from pydantic import AnyUrl

from .code_analyzer import analyze_codebase, format_analysis_report
from .knowledge_base import search_knowledge_base, get_all_guidance
from .risk_calculator import assess_multiple_risks, format_risk_report
from .templates import generate_dpia_template, generate_compliance_checklist

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s"
)
logger = logging.getLogger("dpia-mcp-lite")


class DPIAServer:
    """Lightweight DPIA MCP Server."""
    
    def __init__(self) -> None:
        """Initialize the DPIA server."""
        self.server = Server("dpia-mcp-lite")
        self._setup_handlers()
        logger.info("DPIA MCP Lite server initialized")
    
    def _setup_handlers(self) -> None:
        """Set up MCP protocol handlers."""
        
        @self.server.list_tools()
        async def list_tools() -> list[Tool]:
            """List available DPIA tools."""
            return [
                Tool(
                    name="analyze_codebase_for_dpia",
                    description=(
                        "Analyze a codebase to identify personal data handling, "
                        "data processing activities, and privacy risks. Scans for "
                        "data collection points, storage mechanisms, third-party "
                        "integrations, encryption, access controls, and GDPR "
                        "compliance patterns."
                    ),
                    inputSchema={
                        "type": "object",
                        "properties": {
                            "codebase_path": {
                                "type": "string",
                                "description": "Absolute path to the codebase root directory",
                            },
                            "focus_areas": {
                                "type": "array",
                                "items": {"type": "string"},
                                "description": "Areas to focus on: direct_identifier, indirect_identifier, special_category, tracking, financial",
                            },
                            "scan_depth": {
                                "type": "string",
                                "enum": ["quick", "standard", "deep"],
                                "default": "standard",
                                "description": "Analysis depth",
                            },
                            "language": {
                                "type": "string",
                                "enum": ["no", "en"],
                                "default": "en",
                                "description": "Output language",
                            },
                        },
                        "required": ["codebase_path"],
                    },
                ),
                Tool(
                    name="assess_processing_risk",
                    description=(
                        "Calculate Norwegian DPIA risk matrix using likelihood x "
                        "impact x data sensitivity formula. Returns risk scores "
                        "and recommendations following Datatilsynet methodology."
                    ),
                    inputSchema={
                        "type": "object",
                        "properties": {
                            "identified_risks": {
                                "type": "array",
                                "items": {"type": "string"},
                                "description": "List of identified risks to assess",
                            },
                            "data_sensitivity": {
                                "type": "string",
                                "enum": ["regular", "sensitive", "special_categories"],
                                "default": "regular",
                                "description": "Level of data sensitivity (Art. 9)",
                            },
                            "processing_scale": {
                                "type": "string",
                                "enum": ["small", "medium", "large"],
                                "default": "medium",
                                "description": "Scale of processing",
                            },
                            "language": {
                                "type": "string",
                                "enum": ["no", "en"],
                                "default": "en",
                                "description": "Output language",
                            },
                        },
                        "required": ["identified_risks"],
                    },
                ),
                Tool(
                    name="check_gdpr_compliance",
                    description=(
                        "Check technical implementations against GDPR Article 35 "
                        "requirements and generate a compliance checklist based "
                        "on Datatilsynet guidelines."
                    ),
                    inputSchema={
                        "type": "object",
                        "properties": {
                            "language": {
                                "type": "string",
                                "enum": ["no", "en"],
                                "default": "en",
                                "description": "Output language",
                            },
                        },
                        "required": [],
                    },
                ),
                Tool(
                    name="generate_dpia_template",
                    description=(
                        "Generate a DPIA template document following GDPR Article 35 "
                        "and Datatilsynet guidelines. Includes all required sections "
                        "for a compliant impact assessment."
                    ),
                    inputSchema={
                        "type": "object",
                        "properties": {
                            "project_name": {
                                "type": "string",
                                "description": "Name of the project being assessed",
                            },
                            "language": {
                                "type": "string",
                                "enum": ["no", "en"],
                                "default": "en",
                                "description": "Template language",
                            },
                        },
                        "required": [],
                    },
                ),
                Tool(
                    name="recommend_safeguards",
                    description=(
                        "Get recommendations for technical and organisational "
                        "safeguards to mitigate privacy risks. Based on GDPR "
                        "Article 25 (Data Protection by Design) and Article 32 "
                        "(Security of Processing)."
                    ),
                    inputSchema={
                        "type": "object",
                        "properties": {
                            "risk_areas": {
                                "type": "array",
                                "items": {"type": "string"},
                                "description": "Areas needing safeguards: encryption, access_control, logging, consent, data_minimisation",
                            },
                            "data_types": {
                                "type": "array",
                                "items": {"type": "string"},
                                "description": "Types of personal data being processed",
                            },
                            "language": {
                                "type": "string",
                                "enum": ["no", "en"],
                                "default": "en",
                                "description": "Output language",
                            },
                        },
                        "required": [],
                    },
                ),
                Tool(
                    name="search_documentation",
                    description=(
                        "Search GDPR and Datatilsynet guidance documentation. "
                        "Returns relevant articles, guidelines, and best practices "
                        "for privacy compliance."
                    ),
                    inputSchema={
                        "type": "object",
                        "properties": {
                            "query": {
                                "type": "string",
                                "description": "Search query (keywords or natural language)",
                            },
                            "language": {
                                "type": "string",
                                "enum": ["no", "en"],
                                "default": "en",
                                "description": "Output language",
                            },
                            "limit": {
                                "type": "integer",
                                "default": 5,
                                "description": "Maximum results to return",
                            },
                        },
                        "required": ["query"],
                    },
                ),
            ]
        
        @self.server.call_tool()
        async def call_tool(name: str, arguments: dict[str, Any]) -> list[TextContent]:
            """Handle tool calls."""
            logger.info(f"Tool called: {name}")
            
            match name:
                case "analyze_codebase_for_dpia":
                    return await self._analyze_codebase(arguments)
                case "assess_processing_risk":
                    return await self._assess_risk(arguments)
                case "check_gdpr_compliance":
                    return await self._check_compliance(arguments)
                case "generate_dpia_template":
                    return await self._generate_template(arguments)
                case "recommend_safeguards":
                    return await self._recommend_safeguards(arguments)
                case "search_documentation":
                    return await self._search_documentation(arguments)
                case _:
                    return [TextContent(type="text", text=f"Unknown tool: {name}")]
        
        @self.server.list_prompts()
        async def list_prompts() -> list[Prompt]:
            """List available prompts."""
            return [
                Prompt(
                    name="dpia-assessment",
                    description="Guide through a complete DPIA assessment",
                    arguments=[
                        PromptArgument(name="project_name", description="Project to assess", required=True),
                        PromptArgument(name="language", description="no or en", required=False),
                    ],
                ),
            ]
        
        @self.server.get_prompt()
        async def get_prompt(name: str, arguments: dict[str, str] | None) -> GetPromptResult:
            """Get a prompt."""
            if name == "dpia-assessment":
                project = arguments.get("project_name", "the project") if arguments else "the project"
                lang = arguments.get("language", "en") if arguments else "en"
                
                return GetPromptResult(
                    description="DPIA Assessment Guide",
                    messages=[
                        PromptMessage(
                            role="user",
                            content=TextContent(
                                type="text",
                                text=f"""I need to conduct a Data Protection Impact Assessment (DPIA) for {project}.

Please help me by:
1. First, analyze the codebase for personal data handling
2. Identify and assess privacy risks
3. Check GDPR compliance
4. Generate a DPIA template
5. Recommend appropriate safeguards

Use {'Norwegian' if lang == 'no' else 'English'} for all outputs."""
                            ),
                        ),
                    ],
                )
            
            raise ValueError(f"Unknown prompt: {name}")
        
        @self.server.list_resources()
        async def list_resources() -> list[Resource]:
            """List available resources."""
            return [
                Resource(
                    uri=AnyUrl("gdpr://guidance/all"),
                    name="Complete GDPR Guidance",
                    description="All GDPR articles and Datatilsynet guidance",
                    mimeType="text/markdown",
                ),
            ]
    
    async def _analyze_codebase(self, arguments: dict[str, Any]) -> list[TextContent]:
        """Analyze codebase for DPIA."""
        try:
            path = arguments.get("codebase_path", ".")
            focus = arguments.get("focus_areas")
            depth = arguments.get("scan_depth", "standard")
            lang = arguments.get("language", "en")
            
            result = analyze_codebase(path, focus, depth, lang)
            report = format_analysis_report(result, lang)
            
            return [TextContent(type="text", text=report)]
            
        except Exception as e:
            logger.error(f"Error analyzing codebase: {e}")
            return [TextContent(type="text", text=f"Error: {e!s}")]
    
    async def _assess_risk(self, arguments: dict[str, Any]) -> list[TextContent]:
        """Assess processing risks."""
        try:
            risks = arguments.get("identified_risks", [])
            sensitivity = arguments.get("data_sensitivity", "regular")
            scale = arguments.get("processing_scale", "medium")
            lang = arguments.get("language", "en")
            
            report = assess_multiple_risks(risks, sensitivity, scale, lang)
            formatted = format_risk_report(report, lang)
            
            return [TextContent(type="text", text=formatted)]
            
        except Exception as e:
            logger.error(f"Error assessing risk: {e}")
            return [TextContent(type="text", text=f"Error: {e!s}")]
    
    async def _check_compliance(self, arguments: dict[str, Any]) -> list[TextContent]:
        """Generate compliance checklist."""
        try:
            lang = arguments.get("language", "en")
            checklist = generate_compliance_checklist(lang)
            
            return [TextContent(type="text", text=checklist)]
            
        except Exception as e:
            logger.error(f"Error generating checklist: {e}")
            return [TextContent(type="text", text=f"Error: {e!s}")]
    
    async def _generate_template(self, arguments: dict[str, Any]) -> list[TextContent]:
        """Generate DPIA template."""
        try:
            project = arguments.get("project_name", "[Project Name]")
            lang = arguments.get("language", "en")
            
            template = generate_dpia_template(project, lang)
            
            return [TextContent(type="text", text=template)]
            
        except Exception as e:
            logger.error(f"Error generating template: {e}")
            return [TextContent(type="text", text=f"Error: {e!s}")]
    
    async def _recommend_safeguards(self, arguments: dict[str, Any]) -> list[TextContent]:
        """Recommend safeguards."""
        try:
            risk_areas = arguments.get("risk_areas", [])
            data_types = arguments.get("data_types", [])
            lang = arguments.get("language", "en")
            
            # Search for relevant guidance
            results = []
            
            # Always include general safeguards
            results.extend(search_knowledge_base("safeguards technical measures", lang, 3))
            
            # Add specific guidance based on risk areas
            for area in risk_areas:
                results.extend(search_knowledge_base(area, lang, 2))
            
            # Add guidance for specific data types
            for dtype in data_types:
                if any(kw in dtype.lower() for kw in ["health", "biometric", "genetic", "religion", "political"]):
                    results.extend(search_knowledge_base("special category", lang, 2))
                    break
            
            # Format output
            is_no = lang == "no"
            title = "# Anbefalte sikkerhetstiltak" if is_no else "# Recommended Safeguards"
            
            sections = [title, ""]
            seen_ids = set()
            
            for r in results:
                if r["id"] not in seen_ids:
                    seen_ids.add(r["id"])
                    sections.append(f"## {r['title']}")
                    sections.append("")
                    sections.append(r["content"])
                    sections.append("")
                    sections.append(f"*{r['references']}*")
                    sections.append("")
            
            return [TextContent(type="text", text="\n".join(sections))]
            
        except Exception as e:
            logger.error(f"Error recommending safeguards: {e}")
            return [TextContent(type="text", text=f"Error: {e!s}")]
    
    async def _search_documentation(self, arguments: dict[str, Any]) -> list[TextContent]:
        """Search GDPR documentation."""
        try:
            query = arguments.get("query", "")
            lang = arguments.get("language", "en")
            limit = arguments.get("limit", 5)
            
            results = search_knowledge_base(query, lang, limit)
            
            if not results:
                msg = "Ingen resultater funnet." if lang == "no" else "No results found."
                return [TextContent(type="text", text=msg)]
            
            is_no = lang == "no"
            title = f"# Søkeresultater for: {query}" if is_no else f"# Search Results for: {query}"
            
            sections = [title, ""]
            
            for r in results:
                sections.append(f"## {r['title']}")
                sections.append(f"*{'Kategori' if is_no else 'Category'}: {r['category']} | {'Relevans' if is_no else 'Relevance'}: {r['relevance_score']}*")
                sections.append("")
                sections.append(r["content"])
                sections.append("")
                sections.append(f"**{'Referanser' if is_no else 'References'}:** {r['references']}")
                sections.append("")
                sections.append("---")
                sections.append("")
            
            return [TextContent(type="text", text="\n".join(sections))]
            
        except Exception as e:
            logger.error(f"Error searching documentation: {e}")
            return [TextContent(type="text", text=f"Error: {e!s}")]
    
    async def run_stdio(self) -> None:
        """Run the server using stdio transport."""
        logger.info("Starting DPIA MCP Lite server (stdio)")
        
        async with stdio_server() as (read_stream, write_stream):
            await self.server.run(
                read_stream,
                write_stream,
                self.server.create_initialization_options(),
            )


async def run_http_server(server_instance: DPIAServer) -> None:
    """Run the server in HTTP mode using Streamable HTTP transport."""
    import uuid
    import uvicorn
    from starlette.applications import Starlette
    from starlette.routing import Route, Mount
    from starlette.responses import JSONResponse
    from starlette.middleware.cors import CORSMiddleware
    from mcp.server.streamable_http import StreamableHTTPServerTransport
    
    port = int(os.getenv("HTTP_PORT", "3000"))
    
    # Generate a unique session ID
    session_id = str(uuid.uuid4())
    
    # Create the Streamable HTTP transport with session ID
    transport = StreamableHTTPServerTransport(
        mcp_session_id=session_id,
        is_json_response_enabled=False,
    )
    
    async def health_check(request):
        return JSONResponse({"status": "healthy", "service": "dpia-mcp-lite", "session_id": session_id})
    
    # Create Starlette app mounting the transport's handle_request as the ASGI handler
    app = Starlette(
        routes=[
            Route("/health", health_check, methods=["GET"]),
            Mount("/mcp", app=transport.handle_request),
        ],
    )
    
    app.add_middleware(
        CORSMiddleware,
        allow_origins=["*"],
        allow_methods=["*"],
        allow_headers=["*"],
    )
    
    logger.info(f"Starting DPIA MCP Lite HTTP server on port {port} with session {session_id}")
    
    async def run_server():
        """Run the MCP server with the transport."""
        async with transport.connect() as (read_stream, write_stream):
            await server_instance.server.run(
                read_stream,
                write_stream,
                server_instance.server.create_initialization_options(),
            )
    
    # Start both the HTTP server and the MCP server
    async with asyncio.TaskGroup() as tg:
        tg.create_task(run_server())
        
        config = uvicorn.Config(app, host="0.0.0.0", port=port, log_level="info")
        uvi_server = uvicorn.Server(config)
        tg.create_task(uvi_server.serve())


def main() -> None:
    """Main entry point."""
    transport = os.getenv("TRANSPORT", "http").lower()
    server = DPIAServer()
    
    if transport == "http":
        asyncio.run(run_http_server(server))
    else:
        asyncio.run(server.run_stdio())


if __name__ == "__main__":
    main()
