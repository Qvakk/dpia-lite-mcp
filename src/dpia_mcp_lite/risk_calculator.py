"""
Risk Calculator - Datatilsynet methodology for DPIA risk assessment.

Implements the Norwegian risk matrix: Likelihood x Severity x Data Sensitivity.
"""

from dataclasses import dataclass
from enum import IntEnum


class Likelihood(IntEnum):
    """Likelihood levels according to Datatilsynet methodology."""
    VERY_LOW = 1   # Unlikely to occur
    LOW = 2        # Could happen but unlikely
    MEDIUM = 3     # May occur
    HIGH = 4       # Likely to occur
    VERY_HIGH = 5  # Almost certain


class Severity(IntEnum):
    """Severity levels according to Datatilsynet methodology."""
    NEGLIGIBLE = 1  # Minimal impact
    LOW = 2         # Limited impact, easily remedied
    MEDIUM = 3      # Noticeable impact
    HIGH = 4        # Significant harm
    VERY_HIGH = 5   # Serious harm, irreversible


class DataSensitivity(IntEnum):
    """Data sensitivity multiplier."""
    REGULAR = 1         # Normal personal data (1.0x)
    SENSITIVE = 2       # Sensitive personal data (1.5x)
    SPECIAL_CATEGORY = 3  # Art. 9 special categories (2.0x)


class ProcessingScale(IntEnum):
    """Scale of processing."""
    SMALL = 1   # Few data subjects
    MEDIUM = 2  # Moderate number
    LARGE = 3   # Large scale


@dataclass(slots=True)
class RiskAssessment:
    """Result of a single risk assessment."""
    
    risk_name: str
    likelihood: int
    severity: int
    data_sensitivity: float
    scale_factor: float
    raw_score: float
    adjusted_score: float
    risk_level: str
    recommendations: list[str]


@dataclass(slots=True)
class RiskReport:
    """Complete risk assessment report."""
    
    assessments: list[RiskAssessment]
    overall_risk_level: str
    total_score: float
    dpia_required: bool
    summary: str


# Sensitivity multipliers
SENSITIVITY_MULTIPLIERS = {
    "regular": 1.0,
    "sensitive": 1.5,
    "special_categories": 2.0,
}

# Scale multipliers
SCALE_MULTIPLIERS = {
    "small": 0.8,
    "medium": 1.0,
    "large": 1.3,
}

# Risk level thresholds
RISK_THRESHOLDS = {
    "low": (0, 4),
    "moderate": (5, 12),
    "high": (13, 25),
    "very_high": (26, 100),
}


def assess_risk(
    risk_description: str,
    likelihood: int = 3,
    severity: int = 3,
    data_sensitivity: str = "regular",
    processing_scale: str = "medium",
) -> RiskAssessment:
    """
    Assess a single risk using Datatilsynet methodology.
    
    Args:
        risk_description: Description of the risk
        likelihood: 1-5 likelihood score
        severity: 1-5 severity score
        data_sensitivity: 'regular', 'sensitive', or 'special_categories'
        processing_scale: 'small', 'medium', or 'large'
    
    Returns:
        RiskAssessment with calculated scores
    """
    # Clamp values to valid range
    likelihood = max(1, min(5, likelihood))
    severity = max(1, min(5, severity))
    
    sensitivity_mult = SENSITIVITY_MULTIPLIERS.get(data_sensitivity, 1.0)
    scale_mult = SCALE_MULTIPLIERS.get(processing_scale, 1.0)
    
    raw_score = likelihood * severity
    adjusted_score = raw_score * sensitivity_mult * scale_mult
    
    risk_level = _get_risk_level(adjusted_score)
    recommendations = _get_risk_recommendations(risk_level, data_sensitivity)
    
    return RiskAssessment(
        risk_name=risk_description,
        likelihood=likelihood,
        severity=severity,
        data_sensitivity=sensitivity_mult,
        scale_factor=scale_mult,
        raw_score=raw_score,
        adjusted_score=adjusted_score,
        risk_level=risk_level,
        recommendations=recommendations,
    )


def assess_multiple_risks(
    risks: list[str],
    data_sensitivity: str = "regular",
    processing_scale: str = "medium",
    language: str = "en",
) -> RiskReport:
    """
    Assess multiple risks and generate a comprehensive report.
    
    Args:
        risks: List of risk descriptions
        data_sensitivity: Overall data sensitivity level
        processing_scale: Scale of processing
        language: Output language
    
    Returns:
        RiskReport with all assessments and summary
    """
    assessments = []
    
    for risk in risks:
        # Estimate likelihood and severity from risk description
        likelihood, severity = _estimate_risk_factors(risk)
        
        assessment = assess_risk(
            risk_description=risk,
            likelihood=likelihood,
            severity=severity,
            data_sensitivity=data_sensitivity,
            processing_scale=processing_scale,
        )
        assessments.append(assessment)
    
    # Calculate overall metrics
    if assessments:
        total_score = sum(a.adjusted_score for a in assessments)
        max_score = max(a.adjusted_score for a in assessments)
    else:
        total_score = 0
        max_score = 0
    
    overall_level = _get_risk_level(max_score)
    dpia_required = _requires_dpia(max_score, risks, data_sensitivity)
    
    summary = _generate_summary(
        assessments, overall_level, dpia_required, language
    )
    
    return RiskReport(
        assessments=assessments,
        overall_risk_level=overall_level,
        total_score=total_score,
        dpia_required=dpia_required,
        summary=summary,
    )


def _get_risk_level(score: float) -> str:
    """Determine risk level from score."""
    if score <= 4:
        return "low"
    elif score <= 12:
        return "moderate"
    elif score <= 25:
        return "high"
    else:
        return "very_high"


def _requires_dpia(max_score: float, risks: list[str], data_sensitivity: str) -> bool:
    """Determine if a DPIA is required based on risk and processing characteristics."""
    if max_score >= 26:
        return True
    if data_sensitivity == "special_categories":
        return True

    combined_text = " ".join(risks).lower()
    dpi_triggers = [
        "profil",
        "automated",
        "automatis",
        "systematic",
        "large-scale",
        "large scale",
        "high risk",
    ]

    return any(trigger in combined_text for trigger in dpi_triggers)


def _estimate_risk_factors(risk_description: str) -> tuple[int, int]:
    """Estimate likelihood and severity from risk description."""
    risk_lower = risk_description.lower()
    
    # Default values
    likelihood = 3
    severity = 3
    
    # Adjust likelihood based on keywords
    high_likelihood_words = ["common", "frequent", "likely", "probable", "expected", "routine"]
    low_likelihood_words = ["rare", "unlikely", "improbable", "exceptional", "unusual"]
    
    for word in high_likelihood_words:
        if word in risk_lower:
            likelihood = 4
            break
    for word in low_likelihood_words:
        if word in risk_lower:
            likelihood = 2
            break
    
    # Adjust severity based on keywords
    critical_words = ["breach", "leak", "exposure", "unauthorized access", "identity theft", 
                     "financial loss", "discrimination", "health", "special category"]
    high_severity_words = ["significant", "serious", "major", "extensive", "widespread"]
    low_severity_words = ["minor", "limited", "minimal", "temporary", "easily remedied"]
    
    for word in critical_words:
        if word in risk_lower:
            severity = 5
            break
    for word in high_severity_words:
        if word in risk_lower:
            severity = 4
            break
    for word in low_severity_words:
        if word in risk_lower:
            severity = 2
            break
    
    return likelihood, severity


def _get_risk_recommendations(risk_level: str, data_sensitivity: str) -> list[str]:
    """Get recommendations based on risk level."""
    recommendations = []
    
    if risk_level == "very_high":
        recommendations.extend([
            "Perform full DPIA before processing",
            "Consult with Data Protection Authority",
            "Implement strongest possible safeguards",
            "Consider if processing can be avoided",
        ])
    elif risk_level == "high":
        recommendations.extend([
            "Conduct detailed risk mitigation",
            "Implement enhanced security measures",
            "Regular monitoring and review required",
            "Document all safeguards thoroughly",
        ])
    elif risk_level == "moderate":
        recommendations.extend([
            "Implement standard security measures",
            "Regular review of processing activities",
            "Maintain processing records",
        ])
    else:
        recommendations.extend([
            "Continue with standard practices",
            "Periodic review recommended",
        ])
    
    if data_sensitivity == "special_categories":
        recommendations.insert(0, "Special category data: Explicit consent required (Art. 9)")
    
    return recommendations


def _generate_summary(
    assessments: list[RiskAssessment],
    overall_level: str,
    dpia_required: bool,
    language: str,
) -> str:
    """Generate a summary paragraph."""
    is_norwegian = language == "no"
    
    risk_count = len(assessments)
    high_risks = sum(1 for a in assessments if a.risk_level in ["high", "very_high"])
    
    if is_norwegian:
        if dpia_required:
            return (
                f"Vurderingen identifiserte {risk_count} risikoer, hvorav {high_risks} er "
                f"klassifisert som høy eller svært høy risiko. En fullstendig DPIA er "
                f"påkrevd før behandlingen kan starte. Kontakt Datatilsynet dersom "
                f"risikoene ikke kan reduseres tilstrekkelig."
            )
        elif overall_level == "high":
            return (
                f"Vurderingen identifiserte {risk_count} risikoer med samlet høy risiko. "
                f"Omfattende risikoreduserende tiltak anbefales før behandlingen starter."
            )
        else:
            return (
                f"Vurderingen identifiserte {risk_count} risikoer med samlet {overall_level} "
                f"risikonivå. Standard sikkerhetstiltak bør implementeres."
            )
    else:
        if dpia_required:
            return (
                f"Assessment identified {risk_count} risks, of which {high_risks} are "
                f"classified as high or very high risk. A full DPIA is required before "
                f"processing can begin. Consult with the Data Protection Authority if "
                f"risks cannot be sufficiently mitigated."
            )
        elif overall_level == "high":
            return (
                f"Assessment identified {risk_count} risks with overall high risk level. "
                f"Comprehensive risk mitigation measures are recommended before processing."
            )
        else:
            return (
                f"Assessment identified {risk_count} risks with overall {overall_level} "
                f"risk level. Standard security measures should be implemented."
            )


def format_risk_report(report: RiskReport, language: str = "en") -> str:
    """Format risk report as markdown."""
    is_norwegian = language == "no"
    
    title = "# Risikovurdering (DPIA)" if is_norwegian else "# Risk Assessment (DPIA)"
    
    sections = [title, ""]
    
    # Summary section
    sections.append("## " + ("Sammendrag" if is_norwegian else "Summary"))
    sections.append("")
    sections.append(report.summary)
    sections.append("")
    
    # Overall metrics
    risk_emoji = {
        "low": "🟢",
        "moderate": "🟡", 
        "high": "🟠",
        "very_high": "🔴",
    }[report.overall_risk_level]
    
    level_label = {
        "low": "Lav" if is_norwegian else "Low",
        "moderate": "Moderat" if is_norwegian else "Moderate",
        "high": "Høy" if is_norwegian else "High",
        "very_high": "Svært høy" if is_norwegian else "Very High",
    }[report.overall_risk_level]
    
    sections.append(f"- **{'Samlet risikonivå' if is_norwegian else 'Overall risk level'}:** {risk_emoji} {level_label}")
    sections.append(f"- **{'Total risikoscore' if is_norwegian else 'Total risk score'}:** {report.total_score:.1f}")
    sections.append(f"- **{'DPIA påkrevd' if is_norwegian else 'DPIA required'}:** {'Ja' if report.dpia_required else 'Nei'}" if is_norwegian else f"- **DPIA required:** {'Yes' if report.dpia_required else 'No'}")
    sections.append("")
    
    # Risk matrix
    sections.append("## " + ("Risikomatrise" if is_norwegian else "Risk Matrix"))
    sections.append("")
    
    header = "| Risiko | Sannsynlighet | Alvorlighet | Sensitivitet | Score | Nivå |" if is_norwegian else "| Risk | Likelihood | Severity | Sensitivity | Score | Level |"
    sections.append(header)
    sections.append("|--------|---------------|-------------|--------------|-------|------|")
    
    for a in report.assessments:
        level_text = {
            "low": "🟢 Lav" if is_norwegian else "🟢 Low",
            "moderate": "🟡 Moderat" if is_norwegian else "🟡 Moderate",
            "high": "🟠 Høy" if is_norwegian else "🟠 High",
            "very_high": "🔴 Svært høy" if is_norwegian else "🔴 Very High",
        }[a.risk_level]
        
        risk_short = a.risk_name[:40] + "..." if len(a.risk_name) > 40 else a.risk_name
        sections.append(f"| {risk_short} | {a.likelihood}/5 | {a.severity}/5 | x{a.data_sensitivity:.1f} | {a.adjusted_score:.1f} | {level_text} |")
    
    sections.append("")
    
    # Formula explanation
    sections.append("## " + ("Risikoformel" if is_norwegian else "Risk Formula"))
    sections.append("")
    sections.append("**" + ("Risiko = Sannsynlighet x Alvorlighet x Datakänslighetsfaktor x Skalafaktor" if is_norwegian else "Risk = Likelihood x Severity x Data Sensitivity Factor x Scale Factor") + "**")
    sections.append("")
    
    # Recommendations
    sections.append("## " + ("Anbefalinger" if is_norwegian else "Recommendations"))
    sections.append("")
    
    all_recommendations = set()
    for a in report.assessments:
        all_recommendations.update(a.recommendations)
    
    for rec in sorted(all_recommendations):
        sections.append(f"- {rec}")
    
    return "\n".join(sections)
