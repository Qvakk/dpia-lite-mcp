"""
Code Analyzer - Pattern-based scanner for personal data in code.

Uses regex patterns to detect personal data handling without ML dependencies.
"""

import os
import re
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any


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
PERSONAL_DATA_PATTERNS: dict[str, dict[str, Any]] = {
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
}

# Patterns for security measures (positive findings)
SECURITY_PATTERNS: dict[str, dict[str, str]] = {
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
}

# Third-party service patterns
THIRD_PARTY_PATTERNS: dict[str, dict[str, str]] = {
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
    
    if not root_path.exists():
        return result
    
    # Determine max depth based on scan_depth
    max_depth = {"quick": 2, "standard": 5, "deep": 10}.get(scan_depth, 5)
    
    # Collect files to scan
    files_to_scan = _collect_files(root_path, max_depth)
    result.total_files_scanned = len(files_to_scan)
    
    # Track unique findings
    personal_data_types: set[str] = set()
    third_party_services: set[str] = set()
    security_measures: set[str] = set()
    
    for file_path in files_to_scan:
        try:
            content = file_path.read_text(encoding="utf-8", errors="ignore")
            lines = content.split("\n")
            relative_path = str(file_path.relative_to(root_path))
            
            # Scan for personal data patterns
            for pattern_name, pattern_info in PERSONAL_DATA_PATTERNS.items():
                if focus_areas and pattern_info["category"] not in focus_areas:
                    continue
                    
                regex = re.compile(pattern_info["pattern"], re.IGNORECASE)
                for line_num, line in enumerate(lines, 1):
                    if regex.search(line):
                        personal_data_types.add(pattern_name)
                        result.findings.append(Finding(
                            category=pattern_info["category"],
                            severity=pattern_info["severity"],
                            file_path=relative_path,
                            line_number=line_num,
                            code_snippet=line.strip()[:100],
                            description=pattern_info["description"],
                            recommendation=_get_recommendation(pattern_name, language),
                        ))
            
            # Scan for security measures
            for pattern_name, pattern_info in SECURITY_PATTERNS.items():
                regex = re.compile(pattern_info["pattern"], re.IGNORECASE)
                if regex.search(content):
                    security_measures.add(pattern_info["description"])
            
            # Scan for third-party services
            for pattern_name, pattern_info in THIRD_PARTY_PATTERNS.items():
                regex = re.compile(pattern_info["pattern"], re.IGNORECASE)
                if regex.search(content):
                    third_party_services.add(pattern_info["service"])
                    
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
                    if item.name not in SKIP_DIRECTORIES:
                        _scan_dir(item, depth + 1)
                elif item.is_file():
                    if item.suffix.lower() in SCANNABLE_EXTENSIONS:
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
        "cookies": {
            "en": "Implement cookie consent banner. Categorize cookies and allow granular control.",
            "no": "Implementer samtykke-banner for cookies. Kategoriser cookies og tillat detaljert kontroll.",
        },
        "behavior": {
            "en": "Obtain consent for behavioral tracking. Provide opt-out. Anonymize after analysis.",
            "no": "Innhent samtykke for atferdssporing. Tilby avmelding. Anonymiser etter analyse.",
        },
    }
    
    default = {
        "en": "Review data handling and ensure GDPR compliance.",
        "no": "Gjennomgå datahåndtering og sikre GDPR-samsvar.",
    }
    
    return recommendations.get(pattern_name, default).get(language, default["en"])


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
    sections.append(f"- **{'Medium' if is_norwegian else 'Medium'}:** {medium}")
    sections.append(f"- **{'Lav' if is_norwegian else 'Low'}:** {low}")
    sections.append("")
    
    # Personal data types detected
    if result.personal_data_types:
        sections.append("## " + ("Personopplysningstyper" if is_norwegian else "Personal Data Types Detected"))
        sections.append("")
        for pdt in result.personal_data_types:
            sections.append(f"- {pdt}")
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
                    "medium": "🟡 MEDIUM" if is_norwegian else "🟡 MEDIUM",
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
