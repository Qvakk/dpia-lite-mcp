"""
Code Analyzer - Pattern-based scanner for personal data in code.

Uses pre-compiled regex patterns to detect personal data handling without ML dependencies.
"""

import re
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

# ── Pre-compiled regex patterns ──────────────────────────────────────────

# Compiled patterns for personal data detection
_COMPILED_PERSONAL_DATA: list[tuple[str, re.Pattern[str], str, str, str]] = []
# Compiled patterns for security measures
_COMPILED_SECURITY: list[tuple[re.Pattern[str], str]] = []
# Compiled patterns for third-party services
_COMPILED_THIRD_PARTY: list[tuple[re.Pattern[str], str]] = []


def _compile_patterns() -> None:
    """Pre-compile all regex patterns at module load time for speed."""
    for name, info in _PERSONAL_DATA_PATTERNS.items():
        _COMPILED_PERSONAL_DATA.append((
            name,
            re.compile(info["pattern"], re.IGNORECASE),
            info["severity"],
            info["category"],
            info["description"],
        ))

    for info in _SECURITY_PATTERNS.values():
        _COMPILED_SECURITY.append((
            re.compile(info["pattern"], re.IGNORECASE),
            info["description"],
        ))

    for info in _THIRD_PARTY_PATTERNS.values():
        _COMPILED_THIRD_PARTY.append((
            re.compile(info["pattern"], re.IGNORECASE),
            info["service"],
        ))


@dataclass(slots=True)
class Finding:
    """A single finding from code analysis."""

    category: str
    severity: str  # low, medium, high, critical
    file_path: str
    line_number: int
    code_snippet: str
    description: str
    recommendation: str


@dataclass(slots=True)
class AnalysisResult:
    """Complete analysis result for a codebase."""

    total_files_scanned: int = 0
    findings: list[Finding] = field(default_factory=list)
    personal_data_types: list[str] = field(default_factory=list)
    data_flows: list[dict[str, str]] = field(default_factory=list)
    third_party_services: list[str] = field(default_factory=list)
    security_measures: list[str] = field(default_factory=list)


# Regex patterns for detecting personal data handling
_PERSONAL_DATA_PATTERNS: dict[str, dict[str, Any]] = {
    # Direct identifiers
    "email": {
        "pattern": r"\b(email|e_?mail|mail_?address|user_?email)\b",
        "severity": "medium",
        "category": "direct_identifier",
        "description": "Email address field detected",
    },
    "phone": {
        "pattern": r"\b(phone|telefon|mobile|mobil|phone_?number|tel_?number)\b",
        "severity": "medium",
        "category": "direct_identifier",
        "description": "Phone number field detected",
    },
    "name": {
        "pattern": r"\b(first_?name|last_?name|full_?name|fornavn|etternavn|user_?name|display_?name)\b",
        "severity": "low",
        "category": "direct_identifier",
        "description": "Name field detected",
    },
    "national_id": {
        "pattern": r"\b(ssn|social_?security|personnummer|fodselsnummer|national_?id|nin)\b",
        "severity": "critical",
        "category": "direct_identifier",
        "description": "National ID/SSN field detected - special category",
    },
    "address": {
        "pattern": r"\b(street_?address|postal_?code|zip_?code|city|gate|postnummer|poststed)\b",
        "severity": "medium",
        "category": "direct_identifier",
        "description": "Physical address field detected",
    },
    
    # Indirect identifiers
    "ip_address": {
        "pattern": r"\b(ip_?address|ip_?addr|client_?ip|remote_?addr|x_forwarded_for)\b",
        "severity": "medium",
        "category": "indirect_identifier",
        "description": "IP address handling detected",
    },
    "device_id": {
        "pattern": r"\b(device_?id|udid|imei|hardware_?id|machine_?id)\b",
        "severity": "medium",
        "category": "indirect_identifier",
        "description": "Device identifier detected",
    },
    "user_id": {
        "pattern": r"\b(user_?id|customer_?id|account_?id|member_?id|bruker_?id)\b",
        "severity": "low",
        "category": "indirect_identifier",
        "description": "User identifier detected",
    },
    
    # Sensitive data (Art. 9)
    "health_data": {
        "pattern": r"\b(health|helse|medical|diagnosis|diagnose|patient|pasient|symptom|treatment|behandling)\b",
        "severity": "critical",
        "category": "special_category",
        "description": "Health data detected - GDPR Article 9 special category",
    },
    "biometric": {
        "pattern": r"\b(biometric|fingerprint|face_?id|facial|retina|voice_?print)\b",
        "severity": "critical",
        "category": "special_category",
        "description": "Biometric data detected - GDPR Article 9 special category",
    },
    "genetic": {
        "pattern": r"\b(genetic|dna|genome|hereditary)\b",
        "severity": "critical",
        "category": "special_category",
        "description": "Genetic data detected - GDPR Article 9 special category",
    },
    "religion": {
        "pattern": r"\b(religion|religious|faith|belief|church|mosque|synagogue)\b",
        "severity": "critical",
        "category": "special_category",
        "description": "Religious belief data detected - GDPR Article 9 special category",
    },
    "political": {
        "pattern": r"\b(political_?party|political_?view|voting|election_?preference)\b",
        "severity": "critical",
        "category": "special_category",
        "description": "Political opinion data detected - GDPR Article 9 special category",
    },
    "sexual_orientation": {
        "pattern": r"\b(sexual_?orientation|gender_?identity|lgbtq)\b",
        "severity": "critical",
        "category": "special_category",
        "description": "Sexual orientation data detected - GDPR Article 9 special category",
    },
    
    # Location tracking
    "location": {
        "pattern": r"\b(gps|latitude|longitude|geolocation|location|lokasjon|coordinates)\b",
        "severity": "high",
        "category": "tracking",
        "description": "Location tracking detected",
    },
    
    # Financial data
    "payment": {
        "pattern": r"\b(credit_?card|card_?number|cvv|bank_?account|iban|payment|billing)\b",
        "severity": "high",
        "category": "financial",
        "description": "Financial/payment data detected",
    },
    
    # Tracking and analytics
    "cookies": {
        "pattern": r"\b(cookie|tracking_?id|analytics_?id|session_?id|__utm)\b",
        "severity": "medium",
        "category": "tracking",
        "description": "Cookie/tracking mechanism detected",
    },
    "behavior": {
        "pattern": r"\b(behavior|behaviour|clickstream|pageview|user_?activity|browsing_?history)\b",
        "severity": "medium",
        "category": "tracking",
        "description": "Behavioral tracking detected",
    },

    # AI/ML data handling
    "prompt_data": {
        "pattern": r"\b(prompt_?log|chat_?log|conversation_?history|user_?prompt|input_?prompt)\b",
        "severity": "high",
        "category": "ai_data",
        "description": "AI prompt/user input logging detected - may contain personal data",
    },
    "model_input": {
        "pattern": r"\b(model_?input|inference_?input|llm_?input|embedding_?input)\b",
        "severity": "medium",
        "category": "ai_data",
        "description": "AI model input handling detected",
    },
    "training_data": {
        "pattern": r"\b(training_?data|train_?dataset|fine_?tune|fine_?tuning|treningsdata)\b",
        "severity": "high",
        "category": "ai_data",
        "description": "AI training data detected - verify consent and retention",
    },
    "embedding": {
        "pattern": r"\b(embedding|vector_?store|vector_?db|pinecone|weaviate|chroma|qdrant)\b",
        "severity": "medium",
        "category": "ai_data",
        "description": "Vector embeddings / RAG store detected - may retain personal data",
    },
    "automated_decision": {
        "pattern": r"\b(automated_?decision|automated_?decision_?making|profiling|score_?card|credit_?score|risk_?score)\b",
        "severity": "critical",
        "category": "ai_data",
        "description": "Automated decision-making or profiling detected - GDPR Art. 22 implications",
    },
    "emotion_recognition": {
        "pattern": r"\b(emotion_?recognition|sentiment_?analysis|facial_?emotion|mood_?detection|følelsesgjenkjenning)\b",
        "severity": "critical",
        "category": "ai_data",
        "description": "Emotion recognition detected - high-risk AI / special category considerations",
    },
    "biometric_ai": {
        "pattern": r"\b(face_?recognition|facial_?recognition|voice_?recognition|speaker_?recognition|gait_?recognition)\b",
        "severity": "critical",
        "category": "ai_data",
        "description": "AI biometric recognition detected - GDPR Art. 9 / high-risk AI",
    },
}

# Patterns for security measures (positive findings)
_SECURITY_PATTERNS: dict[str, dict[str, str]] = {
    "encryption": {
        "pattern": r"\b(encrypt|decrypt|aes|rsa|cipher|crypto|hash|bcrypt|argon2|pbkdf2)\b",
        "description": "Encryption mechanism detected",
    },
    "access_control": {
        "pattern": r"\b(rbac|role_?based|permission|authorize|authentication|oauth|jwt|bearer)\b",
        "description": "Access control mechanism detected",
    },
    "logging": {
        "pattern": r"\b(audit_?log|access_?log|security_?log|logger|logging)\b",
        "description": "Logging mechanism detected",
    },
    "pseudonymisation": {
        "pattern": r"\b(pseudonym|anonymize|anonymise|mask|redact|tokenize)\b",
        "description": "Pseudonymisation/anonymisation detected",
    },
    "consent": {
        "pattern": r"\b(consent|gdpr_?consent|privacy_?consent|opt_?in|opt_?out)\b",
        "description": "Consent mechanism detected",
    },
    "ai_governance": {
        "pattern": r"\b(model_?card|model_?registry|ai_?governance|ml_?ops|experiment_?tracking|bias_?audit|fairness_?metrics)\b",
        "description": "AI governance / MLOps mechanism detected",
    },
    "ai_security": {
        "pattern": r"\b(prompt_?injection|jailbreak|model_?theft|adversarial|model_?encryption|llm_?guard|guardrails)\b",
        "description": "AI security / guardrail mechanism detected",
    },
}

# Third-party service patterns
_THIRD_PARTY_PATTERNS: dict[str, dict[str, str]] = {
    "google_analytics": {
        "pattern": r"\b(gtag|google_?analytics|ga\(|UA-\d+)\b",
        "service": "Google Analytics",
    },
    "facebook": {
        "pattern": r"\b(facebook|fb_?pixel|fbq\()\b",
        "service": "Facebook/Meta",
    },
    "stripe": {
        "pattern": r"\b(stripe|sk_live|sk_test|pk_live|pk_test)\b",
        "service": "Stripe (Payment)",
    },
    "aws": {
        "pattern": r"\b(aws|amazon|s3_?bucket|dynamodb|lambda)\b",
        "service": "Amazon Web Services",
    },
    "azure": {
        "pattern": r"\b(azure|microsoft|blob_?storage|cosmos_?db)\b",
        "service": "Microsoft Azure",
    },
    "sendgrid": {
        "pattern": r"\b(sendgrid|sg\.|send_?grid)\b",
        "service": "SendGrid (Email)",
    },
    "twilio": {
        "pattern": r"\b(twilio|sms_?service)\b",
        "service": "Twilio (SMS/Voice)",
    },
    "sentry": {
        "pattern": r"\b(sentry|sentry_?dsn|@sentry)\b",
        "service": "Sentry (Error Tracking)",
    },
    "mixpanel": {
        "pattern": r"\b(mixpanel)\b",
        "service": "Mixpanel (Analytics)",
    },
    "intercom": {
        "pattern": r"\b(intercom)\b",
        "service": "Intercom (Customer Support)",
    },
    "openai": {
        "pattern": r"\b(openai|chatgpt|gpt-4|gpt-3\.5|openai_?api)\b",
        "service": "OpenAI (LLM/API)",
    },
    "anthropic": {
        "pattern": r"\b(anthropic|claude|claude-3|claude-2)\b",
        "service": "Anthropic Claude (LLM/API)",
    },
    "azure_openai": {
        "pattern": r"\b(azure_?openai|openai_?azure)\b",
        "service": "Microsoft Azure OpenAI",
    },
    "google_gemini": {
        "pattern": r"\b(gemini|palm|vertex_?ai|generative_?language)\b",
        "service": "Google Gemini / Vertex AI",
    },
    "huggingface": {
        "pattern": r"\b(huggingface|transformers|hugging_?face|hf_?token)\b",
        "service": "Hugging Face (ML models)",
    },
    "langchain": {
        "pattern": r"\b(langchain|langgraph|langsmith)\b",
        "service": "LangChain (LLM framework)",
    },
    "llamaindex": {
        "pattern": r"\b(llamaindex|llama_?index)\b",
        "service": "LlamaIndex (RAG framework)",
    },
    "pinecone": {
        "pattern": r"\b(pinecone)\b",
        "service": "Pinecone (vector DB)",
    },
    "weaviate": {
        "pattern": r"\b(weaviate)\b",
        "service": "Weaviate (vector DB)",
    },
    "chroma": {
        "pattern": r"\b(chromadb|chroma_?db)\b",
        "service": "Chroma (vector DB)",
    },
    "replicate": {
        "pattern": r"\b(replicate)\b",
        "service": "Replicate (ML inference API)",
    },
}

# File extensions to scan
SCANNABLE_EXTENSIONS = {
    ".py", ".js", ".ts", ".jsx", ".tsx", ".java", ".cs", ".go", ".rb",
    ".php", ".swift", ".kt", ".scala", ".rs", ".cpp", ".c", ".h",
    ".json", ".yaml", ".yml", ".toml", ".env", ".config",
    ".html", ".vue", ".svelte",
}

# Directories to skip
SKIP_DIRECTORIES = {
    "node_modules", ".git", "__pycache__", ".venv", "venv",
    "dist", "build", ".next", ".nuxt", "vendor", "target",
}

ALLOWED_FOCUS_AREAS = {
    "direct_identifier",
    "indirect_identifier",
    "special_category",
    "tracking",
    "financial",
    "ai_data",
}

# Pre-compile all regex patterns at module load time
_compile_patterns()


def analyze_codebase(
    path: str,
    focus_areas: list[str] | None = None,
    scan_depth: str = "standard",
    language: str = "en"
) -> AnalysisResult:
    """
    Analyze a codebase for personal data handling and privacy risks.

    Args:
        path: Path to the codebase root
        focus_areas: Optional list of areas to focus on
        scan_depth: 'quick', 'standard', or 'deep'
        language: Output language ('en' or 'no')

    Returns:
        AnalysisResult with all findings
    """
    result = AnalysisResult()
    root_path = Path(path)

    if not root_path.is_absolute():
        root_path = root_path.resolve()

    if root_path.is_symlink():
        root_path = root_path.resolve()

    # Security: validate path and prevent traversal
    if not root_path.exists() or not root_path.is_dir():
        return result

    if focus_areas is not None:
        invalid_areas = [area for area in focus_areas if area not in ALLOWED_FOCUS_AREAS]
        if invalid_areas:
            raise ValueError(
                f"Invalid focus_areas values: {invalid_areas}. "
                f"Valid options are: {sorted(ALLOWED_FOCUS_AREAS)}"
            )

    # Determine max depth based on scan_depth
    max_depth = {"quick": 2, "standard": 5, "deep": 10}.get(scan_depth, 5)

    # Collect files to scan
    files_to_scan = _collect_files(root_path, max_depth)

    package_repo_root = Path(__file__).resolve().parents[2]
    internal_package_root = package_repo_root / "src" / "dpia_mcp_lite"
    skip_internal_package = root_path == package_repo_root
    if skip_internal_package:
        files_to_scan = [
            file_path
            for file_path in files_to_scan
            if not file_path.is_relative_to(internal_package_root)
        ]

    result.total_files_scanned = len(files_to_scan)

    # Track unique findings
    personal_data_types: set[str] = set()
    third_party_services: set[str] = set()
    security_measures: set[str] = set()

    # Use pre-compiled patterns for speed
    for file_path in files_to_scan:
        if skip_internal_package and file_path.is_relative_to(internal_package_root):
            continue

        try:
            content = file_path.read_text(encoding="utf-8", errors="ignore")
            lines = content.split("\n")
            relative_path = str(file_path.relative_to(root_path))

            # Scan for personal data patterns (pre-compiled)
            for name, regex, severity, category, description in _COMPILED_PERSONAL_DATA:
                if focus_areas and category not in focus_areas:
                    continue
                if category == "ai_data" and scan_depth == "quick" and (not focus_areas or "ai_data" not in focus_areas):
                    continue

                for line_num, line in enumerate(lines, 1):
                    match = regex.search(line)
                    if match:
                        personal_data_types.add(name)
                        result.findings.append(Finding(
                            category=category,
                            severity=severity,
                            file_path=relative_path,
                            line_number=line_num,
                            code_snippet=_get_code_snippet(line, match),
                            description=description,
                            recommendation=_get_recommendation(name, language),
                        ))

            # Scan for security measures (pre-compiled)
            for regex, description in _COMPILED_SECURITY:
                if regex.search(content):
                    security_measures.add(description)

            # Scan for third-party services (pre-compiled)
            for regex, service in _COMPILED_THIRD_PARTY:
                if regex.search(content):
                    third_party_services.add(service)
                    if "AI" in service or "LLM" in service or "ML" in service:
                        result.findings.append(Finding(
                            category="ai_data",
                            severity="medium",
                            file_path=relative_path,
                            line_number=1,
                            code_snippet=service,
                            description=f"Third-party AI/ML service detected: {service}",
                            recommendation=_get_recommendation(service, language),
                        ))

        except (OSError, UnicodeDecodeError):
            continue

    result.personal_data_types = sorted(personal_data_types)
    result.third_party_services = sorted(third_party_services)
    result.security_measures = sorted(security_measures)

    return result


def _collect_files(root: Path, max_depth: int) -> list[Path]:
    """Collect all scannable files up to max_depth."""
    files: list[Path] = []
    
    def _scan_dir(dir_path: Path, depth: int) -> None:
        if depth > max_depth:
            return
        
        try:
            for item in dir_path.iterdir():
                if item.is_dir():
                    if item.name not in SKIP_DIRECTORIES and not item.is_symlink():
                        _scan_dir(item, depth + 1)
                elif item.is_file() and item.suffix.lower() in SCANNABLE_EXTENSIONS:
                    files.append(item)
        except PermissionError:
            pass
    
    _scan_dir(root, 0)
    return files


def _get_recommendation(pattern_name: str, language: str) -> str:
    """Get recommendation for a finding."""
    recommendations = {
        "email": {
            "en": "Ensure email addresses are encrypted at rest and in transit. Implement consent for marketing use.",
            "no": "Sørg for at e-postadresser er kryptert ved lagring og overføring. Innhent samtykke for markedsføringsbruk.",
        },
        "phone": {
            "en": "Encrypt phone numbers and limit access. Document legal basis for collection.",
            "no": "Krypter telefonnumre og begrens tilgang. Dokumenter behandlingsgrunnlag.",
        },
        "name": {
            "en": "Apply data minimisation - collect names only when necessary.",
            "no": "Anvend dataminimering - samle inn navn kun når nødvendig.",
        },
        "national_id": {
            "en": "CRITICAL: National IDs require enhanced protection. Encrypt, limit access, and document strict necessity.",
            "no": "KRITISK: Personnummer krever forsterket beskyttelse. Krypter, begrens tilgang, og dokumenter streng nødvendighet.",
        },
        "address": {
            "en": "Implement address verification and secure storage. Consider pseudonymisation.",
            "no": "Implementer adresseverifikasjon og sikker lagring. Vurder pseudonymisering.",
        },
        "ip_address": {
            "en": "Truncate or hash IP addresses where full precision is not needed. Define retention period.",
            "no": "Trunker eller hash IP-adresser der full presisjon ikke er nødvendig. Definer oppbevaringstid.",
        },
        "device_id": {
            "en": "Use device IDs only for essential functionality. Allow users to reset device identifiers.",
            "no": "Bruk enhets-ID kun for essensiell funksjonalitet. Tillat brukere å tilbakestille enhetsidentifikatorer.",
        },
        "user_id": {
            "en": "Ensure user IDs cannot be linked to identity without additional data.",
            "no": "Sørg for at bruker-ID ikke kan kobles til identitet uten tilleggsdata.",
        },
        "health_data": {
            "en": "SPECIAL CATEGORY: Health data requires explicit consent (Art. 9). Implement highest security measures.",
            "no": "SÆRLIG KATEGORI: Helseopplysninger krever uttrykkelig samtykke (Art. 9). Implementer høyeste sikkerhetstiltak.",
        },
        "biometric": {
            "en": "SPECIAL CATEGORY: Biometric data requires explicit consent. Store templates, not raw data.",
            "no": "SÆRLIG KATEGORI: Biometriske data krever uttrykkelig samtykke. Lagre maler, ikke rådata.",
        },
        "genetic": {
            "en": "SPECIAL CATEGORY: Genetic data requires explicit consent and highest protection level.",
            "no": "SÆRLIG KATEGORI: Genetiske data krever uttrykkelig samtykke og høyeste beskyttelsesnivå.",
        },
        "religion": {
            "en": "SPECIAL CATEGORY: Religious data requires explicit consent. Avoid collection unless strictly necessary.",
            "no": "SÆRLIG KATEGORI: Religiøse data krever uttrykkelig samtykke. Unngå innsamling med mindre strengt nødvendig.",
        },
        "political": {
            "en": "SPECIAL CATEGORY: Political data requires explicit consent. Consider if truly necessary.",
            "no": "SÆRLIG KATEGORI: Politiske data krever uttrykkelig samtykke. Vurder om virkelig nødvendig.",
        },
        "sexual_orientation": {
            "en": "SPECIAL CATEGORY: Requires explicit consent. Implement strict access controls.",
            "no": "SÆRLIG KATEGORI: Krever uttrykkelig samtykke. Implementer streng tilgangskontroll.",
        },
        "location": {
            "en": "Obtain explicit consent for location tracking. Allow users to disable. Minimize precision.",
            "no": "Innhent uttrykkelig samtykke for lokasjonssporing. Tillat brukere å deaktivere. Minimer presisjon.",
        },
        "payment": {
            "en": "Use PCI-DSS compliant payment processors. Never store CVV. Tokenize card numbers.",
            "no": "Bruk PCI-DSS-kompatible betalingsløsninger. Lagre aldri CVV. Tokeniser kortnumre.",
        },
        "ai_model_api": {
            "en": "Review data sharing with external AI APIs. Ensure data processing agreements cover AI inference and model training use.",
            "no": "Gjennomgå datadeling med eksterne AI-API-er. Sørg for at databehandleravtaler dekker AI-inferens og modelltrening.",
        },
        "cookies": {
            "en": "Implement cookie consent banner. Categorize cookies and allow granular control.",
            "no": "Implementer samtykke-banner for cookies. Kategoriser cookies og tillat detaljert kontroll.",
        },
        "behavior": {
            "en": "Obtain consent for behavioral tracking. Provide opt-out. Anonymize after analysis.",
            "no": "Innhent samtykke for atferdssporing. Tilby avmelding. Anonymiser etter analyse.",
        },
        "prompt_data": {
            "en": "AI prompt logs may contain personal data. Apply short retention, access controls, and avoid logging sensitive user inputs.",
            "no": "AI prompt-logger kan inneholde personopplysninger. Bruk kort oppbevaringstid, tilgangskontroll og unngå logging av sensitive brukerinndata.",
        },
        "model_input": {
            "en": "Review what data is sent to AI models. Use data processing agreements and consider regional data residency.",
            "no": "Gjennomgå hvilke data som sendes til AI-modeller. Bruk databehandleravtaler og vurder regional datalagring.",
        },
        "training_data": {
            "en": "CRITICAL: Training data must have a documented legal basis. Verify consent or legitimate interest assessment and retention limits.",
            "no": "KRITISK: Treningsdata må ha dokumentert behandlingsgrunnlag. Verifiser samtykke eller interesseavveining og oppbevaringsgrenser.",
        },
        "embedding": {
            "en": "Vector stores can retain personal data. Implement access control, deletion procedures, and verify embedding reversibility.",
            "no": "Vektordatabaser kan lagre personopplysninger. Implementer tilgangskontroll, slettingsrutiner og verifiser reversibilitet av embeddings.",
        },
        "automated_decision": {
            "en": "CRITICAL: Automated decision-making/profiling triggers GDPR Art. 22. Provide human intervention, explanation, and right to contest.",
            "no": "KRITISK: Automatisert beslutningstaking/profilering utløser GDPR art. 22. Sørg for menneskelig inngripen, forklaring og rett til å bestride.",
        },
        "emotion_recognition": {
            "en": "CRITICAL: Emotion recognition is high-risk AI and may involve special categories. Conduct DPIA and assess AI Act implications.",
            "no": "KRITISK: Følelsesgjenkjenning er høyrisiko-AI og kan omfatte særlige kategorier. Gjennomfør DPIA og vurder AI Act-konsekvenser.",
        },
        "biometric_ai": {
            "en": "CRITICAL: AI biometric recognition is a special category (GDPR Art. 9) and high-risk AI. Requires explicit consent and DPIA.",
            "no": "KRITISK: AI-biometrisk gjenkjenning er særlig kategori (GDPR art. 9) og høyrisiko-AI. Krever uttrykkelig samtykke og DPIA.",
        },
    }
    
    default = {
        "en": "Review data handling and ensure GDPR compliance.",
        "no": "Gjennomgå datahåndtering og sikre GDPR-samsvar.",
    }

    rec = recommendations.get(pattern_name)
    if rec is None:
        # For third-party AI services, return a tailored recommendation if available
        ai_service_recs = {
            "OpenAI (LLM/API)": {
                "en": "Review OpenAI data processing terms, opt out of model training where possible, and ensure no personal data is used for fine-tuning without legal basis.",
                "no": "Gjennomgå OpenAIs databehandlingsvilkår, reserver deg mot modelltrening der mulig, og sørg for at ingen personopplysninger brukes til finjustering uten behandlingsgrunnlag.",
            },
            "Anthropic Claude (LLM/API)": {
                "en": "Review Anthropic data retention and subprocessors. Avoid sending special category data to third-party LLMs.",
                "no": "Gjennomgå Anthroics datalagring og underleverandører. Unngå å sende særlige kategorier av personopplysninger til tredjeparts-LLM-er.",
            },
            "Microsoft Azure OpenAI": {
                "en": "Use Azure OpenAI with data processing agreements. Enable content filtering and logging. Verify data residency and no model training by Microsoft.",
                "no": "Bruk Azure OpenAI med databehandleravtaler. Aktiver innholdsfilter og logging. Verifiser datalagringssted og at Microsoft ikke trener modeller på dataene.",
            },
            "Google Gemini / Vertex AI": {
                "en": "Review Google Cloud data processing terms for Vertex AI. Configure data retention and disable model improvement logging if not required.",
                "no": "Gjennomgå Google Clouds databehandlingsvilkår for Vertex AI. Konfigurer datalagring og deaktiver logging til modellforbedring hvis ikke nødvendig.",
            },
            "Hugging Face (ML models)": {
                "en": "When using Hugging Face models, verify model licenses, hosting location, and whether inference data is logged by the service.",
                "no": "Ved bruk av Hugging Face-modeller, verifiser lisenser, vertssted og om inferensdata logges av tjenesten.",
            },
            "LangChain (LLM framework)": {
                "en": "LangChain itself does not process data, but review all configured LLM providers and vector stores for privacy compliance.",
                "no": "LangChain behandler ikke data i seg selv, men gjennomgå alle konfigurerte LLM-leverandører og vektordatabaser for personvernsamsvar.",
            },
            "LlamaIndex (RAG framework)": {
                "en": "Review what documents are indexed and whether they contain personal data. Implement access control on the vector index.",
                "no": "Gjennomgå hvilke dokumenter som indekseres og om de inneholder personopplysninger. Implementer tilgangskontroll på vektorindeksen.",
            },
            "Pinecone (vector DB)": {
                "en": "Ensure Pinecone metadata does not contain personal data. Verify data residency and deletion capabilities.",
                "no": "Sørg for at Pinecone-metadata ikke inneholder personopplysninger. Verifiser datalagringssted og slettingsmuligheter.",
            },
            "Weaviate (vector DB)": {
                "en": "Review Weaviate access controls and whether embeddings can be reversed to personal data.",
                "no": "Gjennomgå Weaviate-tilgangskontroller og om embeddings kan reverseres til personopplysninger.",
            },
            "Chroma (vector DB)": {
                "en": "For self-hosted Chroma, secure the database and limit access. For cloud versions, verify data processing terms.",
                "no": "For selvhostet Chroma, sikre databasen og begrens tilgang. For skyversjoner, verifiser databehandlingsvilkår.",
            },
            "Replicate (ML inference API)": {
                "en": "Review Replicate privacy policy and whether inputs/outputs are retained or used for model improvement.",
                "no": "Gjennomgå Replicates personvernerklæring og om inndata/utdata lagres eller brukes til modellforbedring.",
            },
        }
        service_rec = ai_service_recs.get(pattern_name, default)
        return service_rec.get(language, default["en"])

    return rec.get(language, default["en"])


def _get_code_snippet(line: str, match: re.Match[str] | None) -> str:
    """Return a sanitized snippet around the matched text."""
    snippet = line.strip().replace("\t", " ")
    if match is not None:
        start, end = match.span()
        window = 40
        start = max(0, start - window)
        end = min(len(line), end + window)
        snippet = line[start:end].strip()
        if start > 0:
            snippet = "..." + snippet
        if end < len(line):
            snippet = snippet + "..."

    if len(snippet) > 140:
        snippet = snippet[:140].rstrip() + "..."

    return snippet


def format_analysis_report(result: AnalysisResult, language: str = "en") -> str:
    """Format analysis results as a markdown report."""
    is_norwegian = language == "no"
    
    title = "# Teknisk DPIA-analyse" if is_norwegian else "# Technical DPIA Analysis"
    
    sections = [title, ""]
    
    # Summary
    sections.append("## " + ("Sammendrag" if is_norwegian else "Summary"))
    sections.append("")
    sections.append(f"- **{'Filer skannet' if is_norwegian else 'Files scanned'}:** {result.total_files_scanned}")
    sections.append(f"- **{'Funn totalt' if is_norwegian else 'Total findings'}:** {len(result.findings)}")
    
    # Count by severity
    critical = sum(1 for f in result.findings if f.severity == "critical")
    high = sum(1 for f in result.findings if f.severity == "high")
    medium = sum(1 for f in result.findings if f.severity == "medium")
    low = sum(1 for f in result.findings if f.severity == "low")
    
    sections.append(f"- **{'Kritisk' if is_norwegian else 'Critical'}:** {critical}")
    sections.append(f"- **{'Høy' if is_norwegian else 'High'}:** {high}")
    sections.append("- **Medium:** " + str(medium))
    sections.append(f"- **{'Lav' if is_norwegian else 'Low'}:** {low}")
    sections.append("")
    
    # Personal data types detected
    if result.personal_data_types:
        sections.append("## " + ("Personopplysningstyper" if is_norwegian else "Personal Data Types Detected"))
        sections.append("")
        for pdt in result.personal_data_types:
            sections.append(f"- {pdt}")
        sections.append("")

    # AI/ML data handling summary
    ai_patterns = [p for p in result.personal_data_types if _PERSONAL_DATA_PATTERNS.get(p, {}).get("category") == "ai_data"]
    if ai_patterns:
        sections.append("## " + ("AI/datahåndtering oppdaget" if is_norwegian else "AI/Data Handling Detected"))
        sections.append("")
        sections.append(
            "Følgende AI/ML-mønstre ble funnet. Vurder AI Act, GDPR art. 22 "
            "og personopplysningsloven § 26 (DPIA)."
            if is_norwegian else
            "The following AI/ML patterns were found. Consider the AI Act, GDPR Art. 22 "
            "and personopplysningsloven § 26 (DPIA)."
        )
        sections.append("")
        for p in ai_patterns:
            sections.append(f"- {p}")
        sections.append("")
    
    # Third-party services
    if result.third_party_services:
        sections.append("## " + ("Tredjepartstjenester" if is_norwegian else "Third-Party Services"))
        sections.append("")
        for service in result.third_party_services:
            sections.append(f"- {service}")
        sections.append("")
    
    # Security measures
    if result.security_measures:
        sections.append("## " + ("Sikkerhetstiltak identifisert" if is_norwegian else "Security Measures Identified"))
        sections.append("")
        for measure in result.security_measures:
            sections.append(f"- ✓ {measure}")
        sections.append("")
    
    # Detailed findings
    if result.findings:
        sections.append("## " + ("Detaljerte funn" if is_norwegian else "Detailed Findings"))
        sections.append("")
        
        # Group by severity
        for severity in ["critical", "high", "medium", "low"]:
            severity_findings = [f for f in result.findings if f.severity == severity]
            if severity_findings:
                severity_label = {
                    "critical": "🔴 KRITISK" if is_norwegian else "🔴 CRITICAL",
                    "high": "🟠 HØY" if is_norwegian else "🟠 HIGH",
                    "medium": "🟡 MEDIUM",
                    "low": "🟢 LAV" if is_norwegian else "🟢 LOW",
                }[severity]
                
                sections.append(f"### {severity_label}")
                sections.append("")
                
                for finding in severity_findings[:20]:  # Limit to 20 per severity
                    sections.append(f"**{finding.file_path}:{finding.line_number}**")
                    sections.append(f"- {finding.description}")
                    sections.append(f"- `{finding.code_snippet}`")
                    sections.append(f"- *{finding.recommendation}*")
                    sections.append("")
    
    return "\n".join(sections)
