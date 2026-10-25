"""
DPIA MCP Lite Server - Lightweight DPIA Code Assessment.

A Model Context Protocol server for Data Protection Impact Assessment
without ML dependencies. Uses pattern matching and static knowledge.

Built with the MCP Python SDK 2.x (MCPServer with @mcp.tool() decorators).
"""

import logging
import os
from typing import Any

from mcp.server import MCPServer
from mcp.types import ToolAnnotations
from starlette.responses import JSONResponse

from .code_analyzer import (
    CodebaseNotFoundError,
    analyze_codebase,
    format_analysis_report,
)

# Aliased because the MCP tool below is deliberately named the same as the
# library function it exposes; the wire name is the API, the import is an
# implementation detail.
from .code_analyzer import analyze_code_snippets as _analyze_code_snippets
from .knowledge_base import search_knowledge_base
from .org_profile import ORG_PROFILE
from .risk_calculator import assess_multiple_risks, format_risk_report
from .templates import generate_compliance_checklist
from .templates import generate_dpia_template as _generate_dpia_template

# __version__ is the single source of truth for the version this image reports.
# The health endpoint reads it, so a version bump cannot leave /health claiming
# an older revision than the one actually serving traffic.
from . import __version__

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

# Every tool here reads. It scans a path or analyses supplied text and returns a
# report; none of them writes, deletes or has a side effect outside the response.
# Advertising that lets a client skip its per-call confirmation prompt, which
# otherwise fires on every invocation and trains the user to click through it.
# `open_world_hint` is left unset: the tools answer from this process and its
# bundled knowledge base, not from an open-ended set of external entities.
# Field names are snake_case for the type checker; the MCP wire format is the
# camelCase alias (`readOnlyHint`), applied on serialisation.
READ_ONLY = ToolAnnotations(read_only_hint=True, destructive_hint=False, idempotent_hint=True)


# ── Tools ────────────────────────────────────────────────────────────────


@mcp.tool(annotations=READ_ONLY)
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

    IMPORTANT: this reads the filesystem of the machine running the SERVER, not
    of the caller. Against a remote server a client-side path does not exist
    here, and the call fails with an explicit error rather than returning an
    empty report. When the server is remote, read the files yourself and call
    `analyze_code_snippets` instead.

    Args:
        codebase_path: Absolute path, on the server, to the codebase root.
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
    except CodebaseNotFoundError as e:
        logger.warning("Codebase path not usable: %s", e)
        return f"Error: {e!s}"
    except Exception as e:
        logger.error("Error analyzing codebase: %s", e)
        return f"Error: {e!s}"


@mcp.tool(annotations=READ_ONLY)
async def analyze_code_snippets(
    files: list[dict[str, str]],
    focus_areas: list[str] | None = None,
    scan_depth: str = "standard",
    language: str = "en",
) -> str:
    """Analyze source documents supplied inline, for when the caller's files are
    not reachable by the server — a remote HTTP MCP server cannot see a client's
    filesystem. Read the files yourself and pass their contents; the analysis is
    identical to `analyze_codebase_for_dpia`.

    Prefer this over passing a path whenever the server is remote.

    Args:
        files: Documents to scan, each an object with a `path` label and its
            `content`, e.g. [{"path": "src/app.py", "content": "..."}]. The
            path is only a label in the report; nothing is read from disk.
        focus_areas: Optional list of areas to focus on. Valid values:
            direct_identifier, indirect_identifier, special_category,
            tracking, financial, ai_data.
        scan_depth: Analysis depth - 'quick' (shallow), 'standard' (default),
            or 'deep' (thorough).
        language: Output language - 'no' for Norwegian, 'en' for English.
    """
    logger.info(
        "analyze_code_snippets called files=%d focus_areas=%s scan_depth=%s language=%s",
        len(files or []),
        focus_areas,
        scan_depth,
        language,
    )
    try:
        result = _analyze_code_snippets(files, focus_areas, scan_depth, language)
        return format_analysis_report(result, language)
    except Exception as e:
        logger.error("Error analyzing snippets: %s", e)
        return f"Error: {e!s}"


@mcp.tool(annotations=READ_ONLY)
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


@mcp.tool(annotations=READ_ONLY)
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


@mcp.tool(annotations=READ_ONLY)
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


@mcp.tool(annotations=READ_ONLY)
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


@mcp.tool(annotations=READ_ONLY)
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


@mcp.tool(annotations=READ_ONLY)
async def get_org_baseline(language: str = "no") -> str:
    """Return the organisation's DPIA baseline - the minimum bar a project must
    meet. Shows which legal frameworks and standards the organisation treats as
    mandatory, which controls must be present, which code patterns are
    forbidden, when a DPIA is required, and the breach-reporting deadlines the
    organisation commits to.

    Use this at the START of a DPIA to know what the organisation requires, and
    after analyze_codebase_for_dpia to check findings against the baseline.

    Args:
        language: Output language - 'no' for Norwegian, 'en' for English.
    """
    logger.info("get_org_baseline called language=%s source=%s", language, ORG_PROFILE.source)
    try:
        p = ORG_PROFILE
        is_no = language == "no"

        sections = [
            f"# {'Organisasjonsbaseline' if is_no else 'Organisation baseline'}: {p.name}",
            "",
            f"**{'Sektor' if is_no else 'Sector'}:** {p.sector}",
            f"**{'Kilde' if is_no else 'Source'}:** {p.source}",
            "",
            p.description,
            "",
            "## " + ("Påkrevde regelverk" if is_no else "Mandatory frameworks"),
            "",
        ]
        for fw in p.mandatory_frameworks:
            sections.append(f"- {fw}")

        sections += [
            "",
            "## " + ("Betingede regelverk" if is_no else "Conditional frameworks"),
            "",
            "| " + ("Kategori" if is_no else "Category") + " | "
            + ("Utløser" if is_no else "Triggers") + " |",
            "|---|---|",
        ]
        for category, frameworks in sorted(p.conditional_frameworks.items()):
            sections.append(f"| {category} | {', '.join(frameworks)} |")

        sections += [
            "",
            "## " + ("Påkrevde standarder" if is_no else "Mandatory standards"),
            "",
        ]
        for std in p.mandatory_standards:
            sections.append(f"- {std}")

        sections += [
            "",
            "## " + ("Påkrevde tiltak (grunnmur)" if is_no else "Required controls (baseline)"),
            "",
        ]
        for m in p.baseline_measures:
            sections.append(f"- {m}")

        sections += [
            "",
            "## " + ("DPIA er påkrevd når" if is_no else "DPIA required when"),
            "",
        ]
        for trigger in p.require_dpia_when:
            sections.append(f"- {trigger}")

        sections += [
            "",
            "## " + ("Forbudte kodemønstre" if is_no else "Forbidden code patterns"),
            "",
            "```",
            ", ".join(p.forbidden_patterns),
            "```",
            "",
            "## " + ("Identitetsnivå (eIDAS)" if is_no else "Assurance level (eIDAS)"),
            "",
            f"**{'Minimum' if is_no else 'Minimum'}:** {p.default_assurance_level}",
            "",
            "## " + ("Varslingsfrister (timer)" if is_no else "Breach reporting deadlines (hours)"),
            "",
            "| " + ("Kanal" if is_no else "Channel") + " | " + ("Timer" if is_no else "Hours") + " |",
            "|---|---|",
        ]
        for channel, hours in sorted(p.breach_reporting_hours.items()):
            sections.append(f"| {channel} | {hours} |")

        sections += [
            "",
            "---",
            "",
            "**" + ("Slik bruker du baselinen" if is_no else "How to use the baseline") + ":**",
            "",
        ]
        if is_no:
            sections += [
                "1. `analyze_codebase_for_dpia` — funn merkes med `baseline_violation`",
                "   når de bryter et forbudt mønster.",
                "2. Sjekk manglende påkrevde tiltak i rapportens baseline-seksjon.",
                "3. Fyll tiltakene inn i DPIA kapittel 5.",
                "4. Verifiser varslingsrutiner mot fristene over.",
            ]
        else:
            sections += [
                "1. `analyze_codebase_for_dpia` — findings are flagged with",
                "   `baseline_violation` when they breach a forbidden pattern.",
                "2. Check missing required controls in the report's baseline section.",
                "3. Carry the controls into DPIA chapter 5.",
                "4. Verify reporting routines against the deadlines above.",
            ]

        return "\n".join(sections)
    except Exception as e:
        logger.error("Error returning org baseline: %s", e)
        return f"Error: {e!s}"


@mcp.tool(annotations=READ_ONLY)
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
                "kb_id": "gdpr",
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
                "lovdata_url": "https://lovdata.no/dokument/NL/lov/2003-05-23-35",
                "short_url": "https://lovdata.no/lov/2003-05-23-35",
                "title_no": "Lov om elektronisk handel (e-handelsloven)",
                "title_en": "Norwegian E-Commerce Act (e-handelsloven)",
            },
            "sikkerhetsloven": {
                "kb_id": "sikkerhetsloven",
                "lovdata_url": "https://lovdata.no/dokument/NL/lov/2018-06-01-24",
                "short_url": "https://lovdata.no/lov/2018-06-01-24",
                "title_no": "Lov om nasjonal sikkerhet (sikkerhetsloven)",
                "title_en": "Norwegian National Security Act (sikkerhetsloven)",
            },
            "eprivacy": {
                "kb_id": "eprivacy",
                "lovdata_url": "https://lovdata.no/dokument/NL/lov/2003-05-23-35",
                "short_url": "https://www.datatilsynet.no/regelverk-og-verktoy/lover-og-regler/",
                "title_no": "ePrivacy-direktivet / ekomloven (informasjonskapsler)",
                "title_en": "ePrivacy Directive / ekomloven (cookies)",
            },
            "helsepersonelloven": {
                "kb_id": "helsepersonelloven",
                "lovdata_url": "https://lovdata.no/dokument/NL/lov/1999-07-02-64",
                "short_url": "https://lovdata.no/lov/1999-07-02-64",
                "title_no": "Lov om helsepersonell (helsepersonelloven)",
                "title_en": "Health Personnel Act (helsepersonelloven)",
            },
            "finanstilsynet": {
                "kb_id": "finanstilsynet",
                "lovdata_url": "https://www.finanstilsynet.no",
                "short_url": "https://www.finanstilsynet.no",
                "title_no": "Finansielle reguleringer (Finanstilsynet)",
                "title_en": "Financial sector regulation (Finanstilsynet)",
            },
            "eu-data-act": {
                "kb_id": "eu-data-act",
                "lovdata_url": "https://eur-lex.europa.eu/eli/reg/2023/2854/oj",
                "short_url": "https://eur-lex.europa.eu/eli/reg/2023/2854/oj",
                "title_no": "EUs dataforordninger (Data Act og Data Governance Act)",
                "title_en": "EU Data Regulations (Data Act and Data Governance Act)",
            },
            "eidas": {
                "kb_id": "eidas",
                "lovdata_url": "https://lovdata.no/dokument/NL/lov/2018-06-15-44",
                "short_url": "https://lovdata.no/lov/2018-06-15-44",
                "title_no": "eIDAS / Lov om elektroniske tillitstjenester",
                "title_en": "eIDAS / Act on Electronic Trust Services",
            },
            "nis2": {
                "kb_id": "nis2",
                "lovdata_url": "https://eur-lex.europa.eu/eli/dir/2022/2555/oj",
                "short_url": "https://eur-lex.europa.eu/eli/dir/2022/2555/oj",
                "title_no": "NIS2 — nettverks- og informasjonssystemsikkerhet",
                "title_en": "NIS2 — cybersecurity of network and information systems",
            },
            "dsa": {
                "kb_id": "dsa",
                "lovdata_url": "https://eur-lex.europa.eu/eli/reg/2022/2065/oj",
                "short_url": "https://eur-lex.europa.eu/eli/reg/2022/2065/oj",
                "title_no": "DSA — forordningen om digitale tjenester",
                "title_en": "DSA — Digital Services Act",
            },
            "nist-privacy-framework": {
                "kb_id": "nist-privacy-framework",
                "lovdata_url": "https://www.nist.gov/privacy-framework",
                "short_url": "https://www.nist.gov/privacy-framework",
                "title_no": "NIST Privacy Framework 1.0",
                "title_en": "NIST Privacy Framework 1.0",
            },
            "nist-csf": {
                "kb_id": "nist-csf",
                "lovdata_url": "https://www.nist.gov/cyberframework",
                "short_url": "https://www.nist.gov/cyberframework",
                "title_no": "NIST Cybersecurity Framework 2.0",
                "title_en": "NIST Cybersecurity Framework 2.0",
            },
            "hipaa": {
                "kb_id": "hipaa",
                "lovdata_url": "https://www.hhs.gov/hipaa/for-professionals/security/index.html",
                "short_url": "https://www.hhs.gov/hipaa/for-professionals/security/index.html",
                "title_no": "HIPAA Security Rule (helsedata, USA)",
                "title_en": "HIPAA Security Rule (health data, US)",
            },
            "owasp-privacy": {
                "kb_id": "owasp-privacy",
                "lovdata_url": "https://owasp.org/www-project-top-10-privacy-risks/",
                "short_url": "https://owasp.org/www-project-top-10-privacy-risks/",
                "title_no": "OWASP Top 10 Privacy Risks",
                "title_en": "OWASP Top 10 Privacy Risks",
            },
            "iso-27701": {
                "kb_id": "iso-27701",
                "lovdata_url": "https://www.iso.org/standard/71670.html",
                "short_url": "https://www.iso.org/standard/71670.html",
                "title_no": "ISO/IEC 27701 — Personverninformasjonsstyring",
                "title_en": "ISO/IEC 27701 — Privacy Information Management",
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


from starlette.responses import JSONResponse


async def health_check(_request) -> JSONResponse:
    """Standard health check for container-platform probes."""
    return JSONResponse({"status": "healthy"})


def main() -> None:
    """Run the MCP server."""
    transport = os.getenv("TRANSPORT", "stdio").lower()
    # 8000 is the conventional container port for this server.
    port = int(os.getenv("HTTP_PORT", "8000"))
    host = os.getenv("HTTP_HOST", "0.0.0.0")
    public_url = os.getenv("PUBLIC_URL", "")

    if transport == "http":
        _run_http(host, port, public_url)
    else:
        logger.info("Starting DPIA MCP Lite server (stdio)")
        mcp.run(transport="stdio")


def _run_http(host: str, port: int, public_url: str) -> None:
    """Run with Streamable HTTP transport (production: behind a reverse proxy).

    Mounts the MCP app inside a Starlette host that owns three things:

      1. The `/health`, `/healthz` and `/ready` probe routes the platform calls. The
         MCP SDK's `custom_route` is NOT used for these: in SDK v2 it is a
         DECORATOR FACTORY (`custom_route(path, methods) -> decorator`), so
         calling it as `custom_route(path, handler, methods=[...])` raises
         `TypeError: got multiple values for argument 'methods'` at start-up
         and the container never boots. Verified against the installed SDK:
         `inspect.signature(MCPServer.custom_route)` is
         `(self, path, methods, name=None, include_in_schema=True)`.

      2. The lifespan. The host app MUST enter `mcp.session_manager.run()`
         around the mounted app, or every request to the MCP path fails.

      3. DNS-rebinding protection. Behind a reverse proxy the request Host is the
         container FQDN, so a Host allowlist is required; `allowed_hosts` comes
         from DPIA_ALLOWED_HOSTS (space-separated).
    """
    from collections.abc import AsyncIterator
    from contextlib import asynccontextmanager

    import uvicorn
    from starlette.applications import Starlette
    from starlette.routing import Mount, Route

    allowed_hosts = [h for h in os.getenv("DPIA_ALLOWED_HOSTS", "").split() if h]

    transport_security = None
    if allowed_hosts:
        from mcp.server.transport_security import TransportSecuritySettings

        transport_security = TransportSecuritySettings(
            enable_dns_rebinding_protection=True,
            allowed_hosts=allowed_hosts,
            allowed_origins=[],
        )
    else:
        logger.warning(
            "DPIA_ALLOWED_HOSTS is not set - DNS-rebinding protection is "
            "disabled. Set it to the container FQDN when deploying behind a reverse proxy."
        )

    mcp_app = mcp.streamable_http_app(
        json_response=True,
        stateless_http=True,
        transport_security=transport_security,
    )

    @asynccontextmanager
    async def lifespan(_app: Starlette) -> AsyncIterator[None]:
        """Own the MCP session manager for the mounted streamable_http_app."""
        async with mcp.session_manager.run():
            logger.info("MCP session manager started")
            yield
        logger.info("MCP session manager stopped")

    async def health(_request) -> JSONResponse:
        return JSONResponse(
            {"status": "healthy", "service": "dpia-mcp-lite", "version": __version__}
        )

    app = Starlette(
        routes=[
            Route("/health", health, methods=["GET"]),
            Route("/healthz", health, methods=["GET"]),
            Route("/ready", health, methods=["GET"]),
            Mount("/", app=mcp_app),
        ],
        lifespan=lifespan,
    )

    logger.info("Starting DPIA MCP Lite server (HTTP) on %s:%d", host, port)
    if public_url:
        logger.info("Public URL: %s", public_url)
    if host == "0.0.0.0":
        logger.warning(
            "HTTP transport is bound to 0.0.0.0. Ensure this server is protected "
            "behind an API gateway, firewall, or private network."
        )

    uvicorn.run(app, host=host, port=port, log_level="info")


if __name__ == "__main__":
    main()
