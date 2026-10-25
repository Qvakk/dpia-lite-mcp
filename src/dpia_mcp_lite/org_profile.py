"""
Organisation baseline - a configurable minimum bar for a DPIA.

A baseline turns the generic legal/standards knowledge base into an
*organisation-specific* requirement set: which frameworks are mandatory,
which controls must be present, which patterns are forbidden, and when a DPIA
is required.

Loading order (first hit wins):
  1. path in ``DPIA_ORG_PROFILE`` (env var) - absolute or relative to CWD
  2. ``/app/org-profile.json``            - baked into the container image
  3. ``org-profile.json`` next to the project root (local development)
  4. built-in ``DEFAULT_PROFILE``          - always usable, never fails

The built-in default deliberately mirrors a Norwegian public-sector body, so
the server behaves sensibly even with no config file at all.
"""

from __future__ import annotations

import json
import logging
import os
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

logger = logging.getLogger("dpia-mcp-lite")

# ── Built-in default profile ───────────────────────────────────────────────
# Mirrors a generic Norwegian public-sector organisation. Any field not
# present in a loaded profile file is inherited from here, so a profile can be
# as small as {"name": "Acme AS"} and still work.
DEFAULT_PROFILE: dict[str, Any] = {
    "name": "Default public-sector baseline",
    "sector": "public_administration",
    "description": (
        "Default public-sector baseline: GDPR/personopplysningsloven as the "
        "floor, plus ePrivacy, eIDAS and NIS2 because public services process "
        "cookies, identity attributes and run critical systems."
    ),

    # Frameworks the organisation treats as in-scope by default.
    "mandatory_frameworks": [
        "gdpr",
        "personopplysningsloven",
        "eprivacy",
        "eidas",
        "nis2",
        "ai-act-norway",
    ],

    # Frameworks that apply only when the project actually touches the area.
    "conditional_frameworks": {
        "special_category": ["helsepersonelloven"],
        "financial": ["finanstilsynet"],
        "ai_data": ["ai-act-norway"],
        "tracking": ["eprivacy"],
        "identity": ["eidas"],
        "public_service": ["sikkerhetsloven"],
    },

    # Standards used to structure controls in DPIA chapter 5.
    "mandatory_standards": [
        "nist-csf",
        "nist-privacy-framework",
        "iso-27701",
        "owasp-privacy",
    ],

    # Categories that force a DPIA regardless of the computed risk score.
    "require_dpia_when": [
        "special_category",
        "ai_data",
        "large_scale",
        "systematic_monitoring",
    ],

    # Controls the organisation requires. A missing one is reported as a gap.
    "baseline_measures": [
        "encryption",
        "access_control",
        "logging",
        "pseudonymisation",
    ],

    # Gap-pattern keys that are unacceptable in production code.
    "forbidden_patterns": [
        "nin_in_payload",
        "pii_in_url",
        "logging_pii",
        "weak_identity_level",
        "no_incident_reporting",
    ],

    # Identity assurance floor for flows that protect personal data.
    "default_assurance_level": "high",

    # Breach-notification deadlines the organisation commits to (hours).
    "breach_reporting_hours": {
        "nis2_early_warning": 24,
        "nis2_incident_notification": 72,
        "gdpr_datatilsynet": 72,
    },

    # Language used for reports when the caller does not specify one.
    "default_language": "no",
}


@dataclass(slots=True)
class OrgProfile:
    """A resolved organisation baseline."""

    name: str
    sector: str
    description: str
    mandatory_frameworks: list[str] = field(default_factory=list)
    conditional_frameworks: dict[str, list[str]] = field(default_factory=dict)
    mandatory_standards: list[str] = field(default_factory=list)
    require_dpia_when: list[str] = field(default_factory=list)
    baseline_measures: list[str] = field(default_factory=list)
    forbidden_patterns: list[str] = field(default_factory=list)
    default_assurance_level: str = "high"
    breach_reporting_hours: dict[str, int] = field(default_factory=dict)
    default_language: str = "no"
    source: str = "built-in default"

    # ── helpers ────────────────────────────────────────────────────────────

    def frameworks_for(self, categories: set[str]) -> list[str]:
        """Mandatory frameworks plus any triggered by the given categories.

        Order is stable (mandatory first, then conditional in catalog order)
        so reports are reproducible.
        """
        frameworks = list(self.mandatory_frameworks)
        for category in sorted(categories):
            for extra in self.conditional_frameworks.get(category, []):
                if extra not in frameworks:
                    frameworks.append(extra)
        return frameworks

    def missing_measures(self, present: list[str]) -> list[str]:
        """Baseline measures that were **not** detected in the codebase.

        ``present`` holds the human-readable security-measure descriptions the
        analyzer produced (e.g. "Encryption mechanism detected"); matching is
        done on the leading keyword so the profile stays readable.
        """
        haystack = " ".join(present).lower()
        return [m for m in self.baseline_measures if m.lower() not in haystack]

    def is_forbidden(self, gap_key: str) -> bool:
        """True when a detected gap pattern violates the baseline."""
        return gap_key in self.forbidden_patterns

    def to_dict(self) -> dict[str, Any]:
        return {
            "name": self.name,
            "sector": self.sector,
            "description": self.description,
            "mandatory_frameworks": self.mandatory_frameworks,
            "conditional_frameworks": self.conditional_frameworks,
            "mandatory_standards": self.mandatory_standards,
            "require_dpia_when": self.require_dpia_when,
            "baseline_measures": self.baseline_measures,
            "forbidden_patterns": self.forbidden_patterns,
            "default_assurance_level": self.default_assurance_level,
            "breach_reporting_hours": self.breach_reporting_hours,
            "default_language": self.default_language,
            "source": self.source,
        }


# Keep profile files readable while avoiding silently-tolerated typos.
_KNOWN_KEYS = set(DEFAULT_PROFILE)

# Bounds so a hostile or broken profile cannot wedge the analyzer.
_MAX_LIST = 200
_MAX_KEY_LEN = 64
_MAX_VALUE_LEN = 500


def _sanitise_list(value: Any, label: str) -> list[str]:
    """Coerce a profile list into a bounded list of short, safe strings."""
    if not isinstance(value, list):
        logger.warning("org profile: %s is not a list - ignoring", label)
        return []
    out: list[str] = []
    for item in value[:_MAX_LIST]:
        if not isinstance(item, str):
            continue
        item = item.strip()[:_MAX_KEY_LEN]
        if item:
            out.append(item)
    return out


def _sanitise_str_map(value: Any, label: str) -> dict[str, list[str]]:
    """Coerce {"category": ["id", ...]} while dropping malformed entries."""
    if not isinstance(value, dict):
        logger.warning("org profile: %s is not an object - ignoring", label)
        return {}
    out: dict[str, list[str]] = {}
    for key, val in list(value.items())[:_MAX_LIST]:
        if not isinstance(key, str):
            continue
        clean = _sanitise_list(val, f"{label}.{key}")
        if clean:
            out[key.strip()[:_MAX_KEY_LEN]] = clean
    return out


def _sanitise_int_map(value: Any, label: str) -> dict[str, int]:
    """Coerce {"name": hours} into a bounded int map."""
    if not isinstance(value, dict):
        logger.warning("org profile: %s is not an object - ignoring", label)
        return {}
    out: dict[str, int] = {}
    for key, val in list(value.items())[:_MAX_LIST]:
        if isinstance(key, str) and isinstance(val, int) and not isinstance(val, bool):
            if 0 < val <= 8760:  # at most one year in hours
                out[key.strip()[:_MAX_KEY_LEN]] = val
    return out


def _build_profile(raw: dict[str, Any], source: str) -> OrgProfile:
    """Merge a raw profile dict onto the default and validate the result."""
    unknown = set(raw) - _KNOWN_KEYS
    if unknown:
        logger.warning(
            "org profile (%s): ignoring unknown keys: %s", source, sorted(unknown)
        )

    def text(key: str) -> str:
        val = raw.get(key, DEFAULT_PROFILE[key])
        if not isinstance(val, str):
            logger.warning("org profile: %s is not a string - using default", key)
            val = DEFAULT_PROFILE[key]
        return val.strip()[:_MAX_VALUE_LEN] or DEFAULT_PROFILE[key]

    # Lists fall back to the default only when the key is absent entirely; an
    # explicitly empty list means "the organisation requires nothing here".
    def list_or_default(key: str) -> list[str]:
        if key not in raw:
            return list(DEFAULT_PROFILE[key])
        return _sanitise_list(raw[key], key)

    def map_or_default(key: str) -> dict[str, list[str]]:
        if key not in raw:
            return {k: list(v) for k, v in DEFAULT_PROFILE[key].items()}
        return _sanitise_str_map(raw[key], key)

    assurance = text("default_assurance_level").lower()
    if assurance not in {"low", "substantial", "high"}:
        logger.warning(
            "org profile: default_assurance_level %r is not an eIDAS level - using 'high'",
            assurance,
        )
        assurance = "high"

    language = text("default_language").lower()
    if language not in {"no", "en"}:
        logger.warning("org profile: default_language %r is not no/en - using 'no'", language)
        language = "no"

    return OrgProfile(
        name=text("name"),
        sector=text("sector"),
        description=text("description"),
        mandatory_frameworks=list_or_default("mandatory_frameworks"),
        conditional_frameworks=map_or_default("conditional_frameworks"),
        mandatory_standards=list_or_default("mandatory_standards"),
        require_dpia_when=list_or_default("require_dpia_when"),
        baseline_measures=list_or_default("baseline_measures"),
        forbidden_patterns=list_or_default("forbidden_patterns"),
        default_assurance_level=assurance,
        breach_reporting_hours=(
            _sanitise_int_map(raw["breach_reporting_hours"], "breach_reporting_hours")
            if "breach_reporting_hours" in raw
            else dict(DEFAULT_PROFILE["breach_reporting_hours"])
        ),
        default_language=language,
        source=source,
    )


def _candidate_paths() -> list[Path]:
    """Profile locations in priority order."""
    paths: list[Path] = []

    env_path = os.getenv("DPIA_ORG_PROFILE", "").strip()
    if env_path:
        paths.append(Path(env_path))

    # Container default (baked into the image).
    paths.append(Path("/app/org-profile.json"))

    # Local development: repo root is two levels above this file.
    paths.append(Path(__file__).resolve().parents[2] / "org-profile.json")

    return paths


def load_org_profile() -> OrgProfile:
    """Resolve the organisation baseline, falling back to the built-in default.

    Never raises: a missing or malformed profile degrades to the default so the
    MCP server always starts.
    """
    for path in _candidate_paths():
        try:
            if not path.is_file():
                continue
            raw = json.loads(path.read_text(encoding="utf-8"))
        except json.JSONDecodeError as exc:
            logger.warning("org profile at %s is not valid JSON (%s) - skipping", path, exc)
            continue
        except OSError as exc:
            logger.warning("org profile at %s could not be read (%s) - skipping", path, exc)
            continue

        if not isinstance(raw, dict):
            logger.warning("org profile at %s must be a JSON object - skipping", path)
            continue

        profile = _build_profile(raw, source=str(path))
        logger.info("loaded org profile %r from %s", profile.name, path)
        return profile

    logger.info("no org profile file found - using the built-in default baseline")
    return _build_profile({}, source="built-in default")


# Resolved once at import: the profile is process-wide and baked or mounted,
# so re-reading per request would only add I/O.
ORG_PROFILE: OrgProfile = load_org_profile()
