"""
DPIA MCP Lite Server - Lightweight DPIA Code Assessment.

A Model Context Protocol server for Data Protection Impact Assessment
without ML dependencies. Uses pattern matching and static knowledge.

Built with MCP SDK 2.0+ (MCPServer with @mcp.tool() decorators).
"""

import logging
import os
from typing import Any

from mcp.server import MCPServer

from .code_analyzer import analyze_codebase, format_analysis_report
from .knowledge_base import search_knowledge_base
from .risk_calculator import assess_multiple_risks, format_risk_report
from .templates import generate_compliance_checklist
from .templates import generate_dpia_template as _generate_dpia_template

# Configure logging (writes to stderr, safe for stdio transport)
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
)
logger = logging.getLogger("dpia-mcp-lite")

# The server generates analysis results on demand and does not persist source code
# or analysis artifacts to disk.
# Initialize MCPServer
mcp = MCPServer("dpia-mcp-lite")


# ── Tools ────────────────────────────────────────────────────────────────


@mcp.tool()
async def analyze_codebase_for_dpia(
    codebase_path: str,
    focus_areas: list[str] | None = None,
    scan_depth: str = "standard",
    language: str = "en",
) -> str:
    """Analyze a codebase to identify personal data handling, data processing
    activities, and privacy risks. Scans for data collection points, storage
    mechanisms, third-party integrations (including AI/LLM services),
    encryption, access controls, and GDPR compliance patterns.

    Args:
        codebase_path: Absolute path to the codebase root directory.
        focus_areas: Optional list of areas to focus on. Valid values:
            direct_identifier, indirect_identifier, special_category,
            tracking, financial, ai_data.
        scan_depth: Analysis depth - 'quick' (shallow), 'standard' (default),
            or 'deep' (thorough).
        language: Output language - 'no' for Norwegian, 'en' for English.
    """
    logger.info(
        "analyze_codebase_for_dpia called path=%s focus_areas=%s scan_depth=%s language=%s",
        codebase_path,
        focus_areas,
        scan_depth,
        language,
    )
    try:
        result = analyze_codebase(codebase_path, focus_areas, scan_depth, language)
        return format_analysis_report(result, language)
    except Exception as e:
        logger.error("Error analyzing codebase: %s", e)
        return f"Error: {e!s}"


@mcp.tool()
async def assess_processing_risk(
    identified_risks: list[str],
    data_sensitivity: str = "regular",
    processing_scale: str = "medium",
    language: str = "en",
) -> str:
    """Calculate Norwegian DPIA risk matrix using likelihood x impact x data
    sensitivity formula. Returns risk scores and recommendations following
    Datatilsynet methodology.

    Args:
        identified_risks: List of risk descriptions to assess.
        data_sensitivity: Level of data sensitivity - 'regular', 'sensitive',
            or 'special_categories' (GDPR Art. 9).
        processing_scale: Scale of processing - 'small', 'medium', or 'large'.
        language: Output language - 'no' for Norwegian, 'en' for English.
    """
    logger.info(
        "assess_processing_risk called risks=%s data_sensitivity=%s processing_scale=%s language=%s",
        identified_risks,
        data_sensitivity,
        processing_scale,
        language,
    )
    try:
        report = assess_multiple_risks(
            identified_risks, data_sensitivity, processing_scale, language
        )
        return format_risk_report(report, language)
    except Exception as e:
        logger.error("Error assessing risk: %s", e)
        return f"Error: {e!s}"


@mcp.tool()
async def check_gdpr_compliance(language: str = "en") -> str:
    """Check technical implementations against GDPR Article 35 requirements
    and generate a compliance checklist based on Datatilsynet guidelines.
    Includes Norwegian legal context and AI/ML-specific requirements.

    Args:
        language: Output language - 'no' for Norwegian, 'en' for English.
    """
    logger.info("check_gdpr_compliance called language=%s", language)
    try:
        return generate_compliance_checklist(language)
    except Exception as e:
        logger.error("Error generating checklist: %s", e)
        return f"Error: {e!s}"


@mcp.tool()
async def generate_dpia_template(
    project_name: str = "[Project Name]",
    language: str = "en",
) -> str:
    """Generate a DPIA template document following GDPR Article 35 and
    Datatilsynet guidelines. Includes all required sections for a compliant
    impact assessment, plus Norwegian legal context and AI/ML sections.

    Args:
        project_name: Name of the project or system being assessed.
        language: Template language - 'no' for Norwegian, 'en' for English.
    """
    logger.info(
        "generate_dpia_template called project_name=%s language=%s",
        project_name,
        language,
    )
    try:
        return _generate_dpia_template(project_name, language)
    except Exception as e:
        logger.error("Error generating template: %s", e)
        return f"Error: {e!s}"


@mcp.tool()
async def recommend_safeguards(
    risk_areas: list[str] | None = None,
    data_types: list[str] | None = None,
    language: str = "en",
) -> str:
    """Get recommendations for technical and organisational safeguards to
    mitigate privacy risks. Based on GDPR Article 25 (Data Protection by
    Design) and Article 32 (Security of Processing).

    Args:
        risk_areas: Areas needing safeguards, e.g. encryption, access_control,
            logging, consent, data_minimisation.
        data_types: Types of personal data being processed (helps tailor
            recommendations for special categories).
        language: Output language - 'no' for Norwegian, 'en' for English.
    """
    logger.info(
        "recommend_safeguards called risk_areas=%s data_types=%s language=%s",
        risk_areas,
        data_types,
        language,
    )
    try:
        areas = risk_areas or []
        types = data_types or []

        results: list[dict[str, Any]] = []
        results.extend(search_knowledge_base("safeguards technical measures", language, 3))

        for area in areas:
            results.extend(search_knowledge_base(area, language, 2))

        for dtype in types:
            if any(kw in dtype.lower() for kw in ["health", "biometric", "genetic", "religion", "political"]):
                results.extend(search_knowledge_base("special category", language, 2))
                break

        is_no = language == "no"
        title = "# Anbefalte sikkerhetstiltak" if is_no else "# Recommended Safeguards"

        sections = [title, ""]
        seen_ids: set[str] = set()

        for r in results:
            if r["id"] not in seen_ids:
                seen_ids.add(r["id"])
                sections.append(f"## {r['title']}")
                sections.append("")
                sections.append(r["content"])
                sections.append("")
                sections.append(f"*{r['references']}*")
                sections.append("")

        return "\n".join(sections)
    except Exception as e:
        logger.error("Error recommending safeguards: %s", e)
        return f"Error: {e!s}"


@mcp.tool()
async def search_documentation(
    query: str,
    language: str = "en",
    limit: int = 5,
) -> str:
    """Search GDPR articles, Datatilsynet guidance, and Norwegian legal
    sources (personopplysningsloven, AI Act, e-handelsloven, sikkerhetsloven).
    Returns relevant articles, guidelines, and best practices for privacy
    compliance with Lovdata links.

    Args:
        query: Search query - keywords or natural language, e.g.
            'personopplysningsloven', 'AI Act high-risk', 'DPIA requirements'.
        language: Output language - 'no' for Norwegian, 'en' for English.
        limit: Maximum number of results to return (default 5).
    """
    logger.info(
        "search_documentation called query=%s language=%s limit=%s",
        query,
        language,
        limit,
    )
    try:
        results = search_knowledge_base(query, language, limit)

        if not results:
            return "Ingen resultater funnet." if language == "no" else "No results found."

        is_no = language == "no"
        title = f"# {'Søkeresultater for' if is_no else 'Search Results for'}: {query}"

        sections = [title, ""]

        for r in results:
            sections.append(f"## {r['title']}")
            sections.append(
                f"*{'Kategori' if is_no else 'Category'}: {r['category']} | "
                f"{'Relevans' if is_no else 'Relevance'}: {r['relevance_score']}*"
            )
            sections.append("")
            sections.append(r["content"])
            sections.append("")
            sections.append(f"**{'Referanser' if is_no else 'References'}:** {r['references']}")
            sections.append("")
            sections.append("---")
            sections.append("")

        return "\n".join(sections)
    except Exception as e:
        logger.error("Error searching documentation: %s", e)
        return f"Error: {e!s}"


@mcp.tool()
async def lookup_norwegian_law(
    law: str,
    provision: str = "",
    language: str = "en",
) -> str:
    """Look up specific Norwegian legal provisions relevant to privacy, data
    protection, and AI compliance. Returns the full text of the provision
    with a direct link to Lovdata or Nkom. Use this to get exact legal text
    for compliance assessments. The AI can open the returned URLs in a browser.

    Args:
        law: Which law to look up. One of:
            'personopplysningsloven' - Norwegian Personal Data Act
            'gdpr' - GDPR as incorporated in Norwegian law
            'ai-act' - EU AI Act with Norwegian implementation guidance
            'e-handelsloven' - Norwegian E-Commerce Act
            'sikkerhetsloven' - Norwegian National Security Act
        provision: Specific provision, e.g. '§ 2', 'Art. 5', 'Art. 22',
            'Art. 35', 'Kapittel 3'. Leave empty for full law overview.
        language: Output language - 'no' for Norwegian, 'en' for English.
    """
    logger.info(
        "lookup_norwegian_law called law=%s provision=%s language=%s",
        law,
        provision,
        language,
    )
    try:
        is_no = language == "no"

        law_map: dict[str, dict[str, str]] = {
            "personopplysningsloven": {
                "kb_id": "personopplysningsloven",
                "lovdata_url": "https://lovdata.no/dokument/NL/lov/2018-06-15-38",
                "short_url": "https://lovdata.no/lov/2018-06-15-38",
                "title_no": "Lov om behandling av personopplysninger (personopplysningsloven)",
                "title_en": "Norwegian Personal Data Act (personopplysningsloven)",
            },
            "gdpr": {
                "kb_id": "art-35",
                "lovdata_url": "https://lovdata.no/dokument/NL/lov/2018-06-15-38/KAPITTEL_gdpr",
                "short_url": "https://lovdata.no/lov/2018-06-15-38",
                "title_no": "Personvernforordningen (GDPR)",
                "title_en": "General Data Protection Regulation (GDPR)",
            },
            "ai-act": {
                "kb_id": "ai-act-norway",
                "lovdata_url": "https://nkom.no/ki/regulering/generell-informasjon",
                "short_url": "https://nkom.no/ki/regulering/generell-informasjon",
                "title_no": "EU AI Act / KI-forordningen",
                "title_en": "EU AI Act / AI Regulation",
            },
            "e-handelsloven": {
                "kb_id": "e-handelsloven",
                "lovdata_url": "https://lovdata.no/dokument/NL/lov/2022-06-17-83",
                "short_url": "https://lovdata.no/lov/2022-06-17-83",
                "title_no": "Lov om elektronisk handel (e-handelsloven)",
                "title_en": "Norwegian E-Commerce Act (e-handelsloven)",
            },
            "sikkerhetsloven": {
                "kb_id": "sikkerhetsloven",
                "lovdata_url": "https://lovdata.no/dokument/NL/lov/2018-06-01-4",
                "short_url": "https://lovdata.no/lov/2018-06-01-4",
                "title_no": "Lov om nasjonal sikkerhet (sikkerhetsloven)",
                "title_en": "Norwegian National Security Act (sikkerhetsloven)",
            },
        }

        info = law_map.get(law)
        if not info:
            return f"Unknown law: {law}. Valid options: {', '.join(law_map)}"

        results = search_knowledge_base(info["kb_id"], language, 1)
        if not results:
            return "Ingen resultater funnet." if is_no else "No results found."

        entry = results[0]
        title = info["title_no"] if is_no else info["title_en"]

        sections = [f"# {title}", ""]
        sections.append(f"**Lovdata:** {info['lovdata_url']}")
        sections.append(f"**{'Kort-URL' if is_no else 'Short URL'}:** {info['short_url']}")
        sections.append("")

        if provision:
            provision_clean = provision.strip().lower()
            sections.append(f"## {'Oppslag' if is_no else 'Lookup'}: {provision}")
            sections.append("")

            if law == "personopplysningsloven":
                sections.extend(_get_personopplysningsloven_links(provision_clean, is_no))
            elif law == "gdpr":
                sections.extend(_get_gdpr_article_links(provision_clean, is_no))

            sections.append("")

        sections.append(entry["content"])
        sections.append("")
        sections.append(f"**{'Referanser' if is_no else 'References'}:** {entry['references']}")

        return "\n".join(sections)
    except Exception as e:
        logger.error("Error looking up Norwegian law: %s", e)
        return f"Error: {e!s}"


# ── Resources ─────────────────────────────────────────────────────────────


@mcp.resource("legal://norway/overview")
def norwegian_legal_overview() -> str:
    """Overview of Norwegian legal sources relevant to privacy and AI compliance."""
    return """# Norwegian Legal Sources for Privacy & AI Compliance

## Primary Legislation (Lovdata)

| Law | Lovdata URL |
|-----|-------------|
| Personopplysningsloven | https://lovdata.no/dokument/NL/lov/2018-06-15-38 |
| E-handelsloven | https://lovdata.no/dokument/NL/lov/2022-06-17-83 |
| Sikkerhetsloven | https://lovdata.no/dokument/NL/lov/2018-06-01-4 |

## EU Regulations

| Regulation | Guidance |
|------------|----------|
| GDPR (EU) 2016/679 | https://lovdata.no/dokument/NL/lov/2018-06-15-38/KAPITTEL_gdpr |
| AI Act (EU) 2024/1689 | https://nkom.no/ki/regulering/generell-informasjon |

## Regulatory Authorities

| Authority | Website |
|-----------|---------|
| Datatilsynet | https://datatilsynet.no |
| Nkom (AI regulation) | https://nkom.no/ki/regulering |
"""


@mcp.resource("legal://norway/personopplysningsloven")
def personopplysningsloven_resource() -> str:
    """Direct link to the full text of personopplysningsloven on Lovdata."""
    return "https://lovdata.no/dokument/NL/lov/2018-06-15-38"


@mcp.resource("legal://norway/gdpr")
def gdpr_resource() -> str:
    """Direct link to GDPR as incorporated in Norwegian law on Lovdata."""
    return "https://lovdata.no/dokument/NL/lov/2018-06-15-38/KAPITTEL_gdpr"


@mcp.resource("legal://eu/ai-act")
def ai_act_resource() -> str:
    """Nkom guidance page for the EU AI Act in Norway."""
    return "https://nkom.no/ki/regulering/generell-informasjon"


# ── Prompts ───────────────────────────────────────────────────────────────


@mcp.prompt()
def dpia_assessment(project_name: str, language: str = "en") -> str:
    """Guide through a complete DPIA assessment for a project.

    Args:
        project_name: Name of the project to assess.
        language: 'no' for Norwegian, 'en' for English.
    """
    lang_name = "Norwegian" if language == "no" else "English"
    return f"""I need to conduct a Data Protection Impact Assessment (DPIA) for {project_name}.

Please help me by:
1. First, analyze the codebase for personal data handling using analyze_codebase_for_dpia
2. Identify and assess privacy risks using assess_processing_risk
3. Check GDPR compliance using check_gdpr_compliance
4. Generate a DPIA template using generate_dpia_template
5. Recommend appropriate safeguards using recommend_safeguards
6. Look up relevant Norwegian law using lookup_norwegian_law

Use {lang_name} for all outputs. Include Lovdata links where applicable."""


# ── Helper functions for Lovdata link generation ──────────────────────────


def _get_personopplysningsloven_links(provision: str, is_no: bool) -> list[str]:
    """Generate specific Lovdata links for personopplysningsloven provisions."""
    base = "https://lovdata.no/dokument/NL/lov/2018-06-15-38"
    links: list[str] = []

    chapter_map: dict[str, str] = {
        "kapittel 1": f"{base}/KAPITTEL_1",
        "kapittel 2": f"{base}/KAPITTEL_2",
        "kapittel 3": f"{base}/KAPITTEL_3",
        "kapittel 4": f"{base}/KAPITTEL_4",
        "kapittel 5": f"{base}/KAPITTEL_5",
        "kapittel 6": f"{base}/KAPITTEL_6",
        "kapittel 7": f"{base}/KAPITTEL_7",
        "kapittel 8": f"{base}/KAPITTEL_8",
        "kapittel 9": f"{base}/KAPITTEL_9",
    }

    section_map: dict[str, str] = {
        "§ 1": f"{base}/KAPITTEL_1",
        "§ 2": f"{base}/KAPITTEL_2",
        "§ 3": f"{base}/KAPITTEL_2",
        "§ 4": f"{base}/KAPITTEL_2",
        "§ 5": f"{base}/KAPITTEL_3",
        "§ 6": f"{base}/KAPITTEL_3",
        "§ 7": f"{base}/KAPITTEL_3",
        "§ 8": f"{base}/KAPITTEL_3",
        "§ 9": f"{base}/KAPITTEL_3",
        "§ 10": f"{base}/KAPITTEL_3",
        "§ 11": f"{base}/KAPITTEL_3",
        "§ 12": f"{base}/KAPITTEL_3",
        "§ 12 a": f"{base}/KAPITTEL_3",
        "§ 13": f"{base}/KAPITTEL_3",
        "§ 14": f"{base}/KAPITTEL_3",
        "§ 15": f"{base}/KAPITTEL_3",
    }

    for key, url in chapter_map.items():
        if key in provision:
            label = f"Kapittel {key.split()[-1]}" if is_no else f"Chapter {key.split()[-1]}"
            links.append(f"- {label}: {url}")

    for key, url in section_map.items():
        if key in provision:
            links.append(f"- {key}: {url}")

    if not links:
        links.append(f"- {'Full lovtekst' if is_no else 'Full text'}: {base}")

    return links


def _get_gdpr_article_links(provision: str, is_no: bool) -> list[str]:
    """Generate specific Lovdata links for GDPR articles."""
    base = "https://lovdata.no/dokument/NL/lov/2018-06-15-38"
    links: list[str] = []

    gdpr_map: dict[str, str] = {
        "art. 5": f"{base}/KAPITTEL_gdpr-2",
        "art. 6": f"{base}/KAPITTEL_gdpr-2",
        "art. 7": f"{base}/KAPITTEL_gdpr-2",
        "art. 8": f"{base}/KAPITTEL_gdpr-2",
        "art. 9": f"{base}/KAPITTEL_gdpr-2",
        "art. 10": f"{base}/KAPITTEL_gdpr-2",
        "art. 11": f"{base}/KAPITTEL_gdpr-2",
        "art. 12": f"{base}/KAPITTEL_gdpr-3",
        "art. 13": f"{base}/KAPITTEL_gdpr-3",
        "art. 14": f"{base}/KAPITTEL_gdpr-3",
        "art. 15": f"{base}/KAPITTEL_gdpr-3",
        "art. 16": f"{base}/KAPITTEL_gdpr-3",
        "art. 17": f"{base}/KAPITTEL_gdpr-3",
        "art. 18": f"{base}/KAPITTEL_gdpr-3",
        "art. 19": f"{base}/KAPITTEL_gdpr-3",
        "art. 20": f"{base}/KAPITTEL_gdpr-3",
        "art. 21": f"{base}/KAPITTEL_gdpr-3",
        "art. 22": f"{base}/KAPITTEL_gdpr-3",
        "art. 23": f"{base}/KAPITTEL_gdpr-3",
        "art. 25": f"{base}/KAPITTEL_gdpr-4",
        "art. 32": f"{base}/KAPITTEL_gdpr-4-2",
        "art. 35": f"{base}/KAPITTEL_gdpr-4-3",
        "art. 36": f"{base}/KAPITTEL_gdpr-4-3",
        "kapittel ii": f"{base}/KAPITTEL_gdpr-2",
        "kapittel iii": f"{base}/KAPITTEL_gdpr-3",
        "kapittel iv": f"{base}/KAPITTEL_gdpr-4",
        "chapter ii": f"{base}/KAPITTEL_gdpr-2",
        "chapter iii": f"{base}/KAPITTEL_gdpr-3",
        "chapter iv": f"{base}/KAPITTEL_gdpr-4",
    }

    for key, url in gdpr_map.items():
        if key in provision:
            links.append(f"- {key.upper()}: {url}")

    if not links:
        links.append(f"- {'Full GDPR-tekst' if is_no else 'Full GDPR text'}: {base}/KAPITTEL_gdpr")

    return links


# ── Entry point ───────────────────────────────────────────────────────────


def main() -> None:
    """Run the MCP server."""
    transport = os.getenv("TRANSPORT", "stdio").lower()
    port = int(os.getenv("HTTP_PORT", "3000"))
    host = os.getenv("HTTP_HOST", "0.0.0.0")
    public_url = os.getenv("PUBLIC_URL", "")

    if transport == "http":
        logger.info("Starting DPIA MCP Lite server (HTTP) on %s:%d", host, port)
        if public_url:
            logger.info("Public URL: %s", public_url)
        if host == "0.0.0.0":
            logger.warning(
                "HTTP transport is bound to 0.0.0.0. Ensure this server is protected "
                "behind APIM, firewall, or private network." 
            )
        mcp.run(transport="streamable-http", host=host, port=port)
    else:
        logger.info("Starting DPIA MCP Lite server (stdio)")
        mcp.run(transport="stdio")


if __name__ == "__main__":
    main()
