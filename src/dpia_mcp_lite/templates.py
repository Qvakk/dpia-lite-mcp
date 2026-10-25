"""
DPIA Templates - Norwegian and English DPIA document templates.

Based on GDPR Article 35 requirements and Datatilsynet guidelines.
"""


def generate_dpia_template(
    project_name: str = "[Project Name]",
    language: str = "en",
    include_sections: list[str] | None = None,
) -> str:
    """
    Generate a DPIA template document.
    
    Args:
        project_name: Name of the project/system being assessed
        language: 'no' for Norwegian, 'en' for English
        include_sections: Optional list of sections to include
    
    Returns:
        Markdown formatted DPIA template
    """
    if language == "no":
        template = _generate_norwegian_template(project_name)
    else:
        template = _generate_english_template(project_name)

    if include_sections:
        # Filter template to only keep requested sections (identified by ## Heading)
        lines = template.splitlines()
        filtered = []
        current_section = None
        
        for line in lines:
            if line.startswith("## "):
                section_title = line[3:].strip().lower()
                # Check if this section is explicitly requested
                current_section = any(s.lower() in section_title for s in include_sections)
            
            if current_section or not line.startswith("## "):
                filtered.append(line)
        
        return "\n".join(filtered)

    return template


def _generate_norwegian_template(project_name: str) -> str:
    """Generate Norwegian DPIA template."""
    return f"""# VURDERING AV PERSONVERNKONSEKVENSER (DPIA)

**Prosjekt:** {project_name}
**Dato:** [DD.MM.ÅÅÅÅ]
**Versjon:** 1.0
**Ansvarlig:** [Navn]
**Godkjent av:** [DPO/Ledelse]

---

## 1. INNLEDNING

### 1.1 Formål med DPIA
Denne vurderingen av personvernkonsekvenser (DPIA) er utarbeidet i henhold til 
GDPR artikkel 35 for å identifisere og minimere personvernrisiko knyttet til 
{project_name}.

### 1.2 Bakgrunn
[Beskriv bakgrunnen for prosjektet/systemet og hvorfor en DPIA er nødvendig]

### 1.3 Omfang
[Definer omfanget av vurderingen]

---

## 2. BESKRIVELSE AV BEHANDLINGEN

### 2.1 Behandlingens art
| Aspekt | Beskrivelse |
|--------|-------------|
| **Hva behandles?** | [Typer personopplysninger] |
| **Hvem behandles?** | [Kategorier av registrerte] |
| **Hvorfor behandles?** | [Formål med behandlingen] |
| **Hvordan behandles?** | [Behandlingsaktiviteter] |
| **Hvor lenge?** | [Oppbevaringstid] |

### 2.2 Personopplysninger som behandles

| Kategori | Eksempler | Særlig kategori (Art. 9)? |
|----------|-----------|---------------------------|
| Identifikasjon | [Navn, e-post, etc.] | Nei |
| Kontakt | [Adresse, telefon, etc.] | Nei |
| [Tilleggskategori] | [Eksempler] | [Ja/Nei] |

### 2.3 Dataflyt
[Beskriv hvordan data flyter gjennom systemet, fra innsamling til sletting]

```
[Innsamling] → [Behandling] → [Lagring] → [Eventuell deling] → [Sletting]
```

### 2.4 Databehandlere og tredjeparter

| Tjeneste/Leverandør | Rolle | Land | Overføringsgrunnlag |
|---------------------|-------|------|---------------------|
| [Tjeneste] | Databehandler | [Land] | [Grunnlag] |

---

## 3. BEHANDLINGSGRUNNLAG

### 3.1 Rettslig grunnlag (Art. 6)
- [ ] a) Samtykke
- [ ] b) Avtale
- [ ] c) Rettslig forpliktelse
- [ ] d) Vitale interesser
- [ ] e) Offentlig interesse/myndighetsutøvelse
- [ ] f) Berettiget interesse

**Begrunnelse:** [Forklar valgt grunnlag]

### 3.2 Særlige kategorier (Art. 9)
*Dersom særlige kategorier behandles*

- [ ] a) Uttrykkelig samtykke
- [ ] b) Arbeidsrettslige forpliktelser
- [ ] [Andre relevante unntak]

### 3.3 Nødvendighet og forholdsmessighet
[Begrunn hvorfor behandlingen er nødvendig og forholdsmessig for å oppnå formålet]

### 3.4 Norsk rettslig kontekst
- [ ] Personopplysningsloven (lov 15.06.2018 nr. 38) vurdert: https://lovdata.no/dokument/NL/lov/2018-06-15-38
- [ ] EØS-relevante regler (f.eks. AI Act) vurdert
- [ ] Datatilsynets veiledere og metodikk benyttet
- [ ] Eventuell konsultasjon med Datatilsynet vurdert (GDPR art. 36)

---

## 4. RISIKOVURDERING

### 4.1 Identifiserte risikoer

| # | Risiko | Sannsynlighet | Alvorlighet | Risikoscore |
|---|--------|---------------|-------------|-------------|
| 1 | [Risiko] | [1-5] | [1-5] | [Score] |
| 2 | [Risiko] | [1-5] | [1-5] | [Score] |

**Risikoformel:** Sannsynlighet x Alvorlighet x Datasensitivitetsfaktor

### 4.2 Risikonivåer
- 🟢 **1-4:** Lav risiko
- 🟡 **5-12:** Moderat risiko
- 🟠 **13-25:** Høy risiko
- 🔴 **26+:** Svært høy risiko

---

## 5. TILTAK OG KONTROLLER

### 5.1 Tekniske tiltak

| Tiltak | Status | Ansvarlig | Frist |
|--------|--------|-----------|-------|
| Kryptering ved lagring | [ ] Implementert | [Navn] | [Dato] |
| Kryptering ved overføring | [ ] Implementert | [Navn] | [Dato] |
| Tilgangskontroll (RBAC) | [ ] Implementert | [Navn] | [Dato] |
| Logging og revisjonsspor | [ ] Implementert | [Navn] | [Dato] |
| Automatisk sletting | [ ] Implementert | [Navn] | [Dato] |

### 5.2 Organisatoriske tiltak

| Tiltak | Status | Ansvarlig | Frist |
|--------|--------|-----------|-------|
| Opplæring av ansatte | [ ] Gjennomført | [Navn] | [Dato] |
| Databehandleravtaler | [ ] Signert | [Navn] | [Dato] |
| Rutiner for sikkerhetsbrudd | [ ] Etablert | [Navn] | [Dato] |

### 5.3 Restrisiko
[Beskriv gjenværende risiko etter at tiltak er implementert]

### 5.4 Særlige vurderinger for AI/ML (hvis relevant)
- [ ] AI Act-risikoklasse vurdert (forbudt / høy / begrenset / minimal)
- [ ] GDPR art. 22 (automatiserte individuelle beslutninger) vurdert
- [ ] Profilering og mulig diskriminering vurdert
- [ ] Treningsdata, prompt-logger og modellparametre vurdert som personopplysninger
- [ ] Menneskelig tilsyn og ankeprosedyre etablert
- [ ] Modellkort / teknisk dokumentasjon utarbeidet

---

## 6. DE REGISTRERTES RETTIGHETER

### 6.1 Informasjonsplikt
- [ ] Personvernerklæring oppdatert
- [ ] Informasjon gis ved innsamling

### 6.2 Rettigheter ivaretatt
- [ ] Innsyn (Art. 15)
- [ ] Retting (Art. 16)
- [ ] Sletting (Art. 17)
- [ ] Begrensning (Art. 18)
- [ ] Dataportabilitet (Art. 20)
- [ ] Innsigelse (Art. 21)

---

## 7. KONKLUSJON

### 7.1 Samlet vurdering
[Oppsummer om behandlingen kan gjennomføres og under hvilke forutsetninger]

### 7.2 Godkjenning

| Rolle | Navn | Signatur | Dato |
|-------|------|----------|------|
| Prosjektleder | | | |
| Personvernombud | | | |
| Behandlingsansvarlig | | | |

---

## 8. VEDLEGG

- [ ] A: Detaljert teknisk arkitektur
- [ ] B: Databehandleravtaler
- [ ] C: Risikoanalyse (utvidet)
- [ ] D: Personvernerklæring

---

*Denne DPIA skal gjennomgås og oppdateres ved vesentlige endringer i behandlingen.*
"""


def _generate_english_template(project_name: str) -> str:
    """Generate English DPIA template."""
    return f"""# DATA PROTECTION IMPACT ASSESSMENT (DPIA)

**Project:** {project_name}
**Date:** [DD/MM/YYYY]
**Version:** 1.0
**Responsible:** [Name]
**Approved by:** [DPO/Management]

---

## 1. INTRODUCTION

### 1.1 Purpose of DPIA
This Data Protection Impact Assessment (DPIA) has been prepared in accordance with 
GDPR Article 35 to identify and minimise privacy risks related to {project_name}.

### 1.2 Background
[Describe the background of the project/system and why a DPIA is necessary]

### 1.3 Scope
[Define the scope of the assessment]

---

## 2. DESCRIPTION OF PROCESSING

### 2.1 Nature of Processing
| Aspect | Description |
|--------|-------------|
| **What is processed?** | [Types of personal data] |
| **Whose data?** | [Categories of data subjects] |
| **Why processed?** | [Purpose of processing] |
| **How processed?** | [Processing activities] |
| **How long?** | [Retention period] |

### 2.2 Personal Data Processed

| Category | Examples | Special Category (Art. 9)? |
|----------|----------|---------------------------|
| Identification | [Name, email, etc.] | No |
| Contact | [Address, phone, etc.] | No |
| [Additional category] | [Examples] | [Yes/No] |

### 2.3 Data Flow
[Describe how data flows through the system, from collection to deletion]

```
[Collection] → [Processing] → [Storage] → [Sharing if any] → [Deletion]
```

### 2.4 Processors and Third Parties

| Service/Provider | Role | Country | Transfer Basis |
|------------------|------|---------|----------------|
| [Service] | Processor | [Country] | [Basis] |

---

## 3. LEGAL BASIS

### 3.1 Legal Basis (Art. 6)
- [ ] a) Consent
- [ ] b) Contract
- [ ] c) Legal obligation
- [ ] d) Vital interests
- [ ] e) Public interest/official authority
- [ ] f) Legitimate interests

**Justification:** [Explain chosen basis]

### 3.2 Special Categories (Art. 9)
*If special categories are processed*

- [ ] a) Explicit consent
- [ ] b) Employment obligations
- [ ] [Other relevant exceptions]

### 3.3 Necessity and Proportionality
[Justify why processing is necessary and proportionate to achieve the purpose]

### 3.4 Norwegian Legal Context
- [ ] Norwegian Personal Data Act (Act of 15 June 2018 No. 38) considered: https://lovdata.no/dokument/NL/lov/2018-06-15-38
- [ ] EEA-relevant rules (e.g. AI Act) considered
- [ ] Datatilsynet guidance and methodology used
- [ ] Prior consultation with Datatilsynet assessed (GDPR Art. 36)

---

## 4. RISK ASSESSMENT

### 4.1 Identified Risks

| # | Risk | Likelihood | Severity | Risk Score |
|---|------|------------|----------|------------|
| 1 | [Risk] | [1-5] | [1-5] | [Score] |
| 2 | [Risk] | [1-5] | [1-5] | [Score] |

**Risk Formula:** Likelihood x Severity x Data Sensitivity Factor

### 4.2 Risk Levels
- 🟢 **1-4:** Low risk
- 🟡 **5-12:** Moderate risk
- 🟠 **13-25:** High risk
- 🔴 **26+:** Very high risk

---

## 5. MEASURES AND CONTROLS

### 5.1 Technical Measures

| Measure | Status | Responsible | Deadline |
|---------|--------|-------------|----------|
| Encryption at rest | [ ] Implemented | [Name] | [Date] |
| Encryption in transit | [ ] Implemented | [Name] | [Date] |
| Access control (RBAC) | [ ] Implemented | [Name] | [Date] |
| Logging and audit trail | [ ] Implemented | [Name] | [Date] |
| Automatic deletion | [ ] Implemented | [Name] | [Date] |

### 5.2 Organisational Measures

| Measure | Status | Responsible | Deadline |
|---------|--------|-------------|----------|
| Staff training | [ ] Completed | [Name] | [Date] |
| Data processing agreements | [ ] Signed | [Name] | [Date] |
| Breach response procedures | [ ] Established | [Name] | [Date] |

### 5.3 Residual Risk
[Describe remaining risk after measures are implemented]

### 5.4 AI/ML Specific Considerations (if relevant)
- [ ] AI Act risk class assessed (prohibited / high / limited / minimal)
- [ ] GDPR Art. 22 (automated individual decision-making) considered
- [ ] Profiling and potential discrimination assessed
- [ ] Training data, prompt logs and model parameters assessed as personal data
- [ ] Human oversight and appeal procedure established
- [ ] Model card / technical documentation prepared

---

## 6. DATA SUBJECT RIGHTS

### 6.1 Information Duty
- [ ] Privacy notice updated
- [ ] Information provided at collection

### 6.2 Rights Supported
- [ ] Access (Art. 15)
- [ ] Rectification (Art. 16)
- [ ] Erasure (Art. 17)
- [ ] Restriction (Art. 18)
- [ ] Data portability (Art. 20)
- [ ] Objection (Art. 21)

---

## 7. CONCLUSION

### 7.1 Overall Assessment
[Summarise whether processing can proceed and under what conditions]

### 7.2 Approval

| Role | Name | Signature | Date |
|------|------|-----------|------|
| Project Lead | | | |
| Data Protection Officer | | | |
| Data Controller | | | |

---

## 8. APPENDICES

- [ ] A: Detailed technical architecture
- [ ] B: Data processing agreements
- [ ] C: Risk analysis (extended)
- [ ] D: Privacy notice

---

*This DPIA shall be reviewed and updated upon significant changes to processing.*
"""


def generate_compliance_checklist(language: str = "en") -> str:
    """Generate a GDPR Article 35 compliance checklist."""
    if language == "no":
        return _generate_norwegian_checklist()
    else:
        return _generate_english_checklist()


def _generate_norwegian_checklist() -> str:
    """Generate Norwegian compliance checklist."""
    return """# GDPR ARTIKKEL 35 SAMSVARSJEKKLISTE

## Krav til DPIA

### Når er DPIA påkrevd? (Art. 35.3)
- [ ] Systematisk og omfattende evaluering av personlige aspekter (profilering)
- [ ] Behandling i stor skala av særlige kategorier (Art. 9)
- [ ] Systematisk overvåking av offentlig tilgjengelig område i stor skala

### DPIA-innhold (Art. 35.7)
- [ ] Systematisk beskrivelse av behandlingsaktivitetene
- [ ] Beskrivelse av formålene med behandlingen
- [ ] Vurdering av nødvendighet og forholdsmessighet
- [ ] Vurdering av risikoer for de registrertes rettigheter
- [ ] Tiltak for å håndtere risikoene

### Tekniske krav (Art. 25, 32)
- [ ] Innebygd personvern (Privacy by Design)
- [ ] Personvern som standard (Privacy by Default)
- [ ] Kryptering av personopplysninger
- [ ] Evne til å sikre konfidensialitet, integritet, tilgjengelighet
- [ ] Prosess for regelmessig testing av sikkerhetstiltak

### Organisatoriske krav
- [ ] Behandlingsprotokoll (Art. 30)
- [ ] Databehandleravtaler (Art. 28)
- [ ] Rutiner for avvikshandtering (Art. 33, 34)
- [ ] Personvernombud konsultert (Art. 35.2)

### Norsk rettslig kontekst
- [ ] Personopplysningsloven (lov 15.06.2018 nr. 38) vurdert: https://lovdata.no/dokument/NL/lov/2018-06-15-38
- [ ] Datatilsynet konsultert ved høy risiko (personopplysningsloven § 27)
- [ ] EØS-relevante regler (AI Act) vurdert

### AI/ML-spesifikke krav (hvis relevant)
- [ ] AI Act-risikoklasse vurdert
- [ ] GDPR art. 22 (automatiserte beslutninger) vurdert
- [ ] Treningsdata og prompt-logger vurdert som personopplysninger
- [ ] Menneskelig tilsyn etablert
- [ ] Modellkort / teknisk dokumentasjon utarbeidet

### De registrertes rettigheter
- [ ] Informasjonsplikt oppfylt (Art. 13, 14)
- [ ] Innsynsrett sikret (Art. 15)
- [ ] Rett til retting sikret (Art. 16)
- [ ] Rett til sletting sikret (Art. 17)
- [ ] Rett til dataportabilitet sikret (Art. 20)
"""


def _generate_english_checklist() -> str:
    """Generate English compliance checklist."""
    return """# GDPR ARTICLE 35 COMPLIANCE CHECKLIST

## DPIA Requirements

### When is DPIA Required? (Art. 35.3)
- [ ] Systematic and extensive evaluation of personal aspects (profiling)
- [ ] Large-scale processing of special categories (Art. 9)
- [ ] Systematic monitoring of publicly accessible area on large scale

### DPIA Content (Art. 35.7)
- [ ] Systematic description of processing activities
- [ ] Description of purposes of processing
- [ ] Assessment of necessity and proportionality
- [ ] Assessment of risks to data subjects' rights
- [ ] Measures to address the risks

### Technical Requirements (Art. 25, 32)
- [ ] Data protection by design
- [ ] Data protection by default
- [ ] Encryption of personal data
- [ ] Ability to ensure confidentiality, integrity, availability
- [ ] Process for regular testing of security measures

### Organisational Requirements
- [ ] Records of processing (Art. 30)
- [ ] Data processing agreements (Art. 28)
- [ ] Breach notification procedures (Art. 33, 34)
- [ ] DPO consulted (Art. 35.2)

### Norwegian Legal Context
- [ ] Norwegian Personal Data Act (Act of 15 June 2018 No. 38) considered: https://lovdata.no/dokument/NL/lov/2018-06-15-38
- [ ] Datatilsynet consulted for high risk (personopplysningsloven § 27)
- [ ] EEA-relevant rules (AI Act) considered

### AI/ML Specific Requirements (if relevant)
- [ ] AI Act risk class assessed
- [ ] GDPR Art. 22 (automated decision-making) considered
- [ ] Training data and prompt logs assessed as personal data
- [ ] Human oversight established
- [ ] Model card / technical documentation prepared

### Data Subject Rights
- [ ] Information duty fulfilled (Art. 13, 14)
- [ ] Right of access ensured (Art. 15)
- [ ] Right to rectification ensured (Art. 16)
- [ ] Right to erasure ensured (Art. 17)
- [ ] Right to data portability ensured (Art. 20)
"""
