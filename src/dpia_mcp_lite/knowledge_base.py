"""
GDPR Knowledge Base - Static guidance for DPIA assessments.

Contains Norwegian and English GDPR/Datatilsynet guidance for keyword search.
No ML required - uses simple text matching.
"""

from dataclasses import dataclass


@dataclass(slots=True)
class GuidanceEntry:
    """A single guidance entry with searchable content."""
    
    id: str
    title: str
    category: str
    keywords: list[str]
    content_no: str
    content_en: str
    article_refs: list[str]


# Core GDPR Articles relevant to DPIA
GDPR_ARTICLES: dict[str, GuidanceEntry] = {
    "art-5": GuidanceEntry(
        id="art-5",
        title="Principles relating to processing of personal data",
        category="principles",
        keywords=["lawfulness", "fairness", "transparency", "purpose limitation", 
                  "data minimisation", "accuracy", "storage limitation", "integrity", 
                  "confidentiality", "accountability"],
        content_no="""
## GDPR Artikkel 5 - Prinsipper for behandling

Personopplysninger skal:
a) behandles på en lovlig, rettferdig og åpen måte (lovlighet, rettferdighet, åpenhet)
b) samles inn for spesifikke, uttrykkelig angitte og berettigede formål (formålsbegrensning)
c) være adekvate, relevante og begrenset til det som er nødvendig (dataminimering)
d) være korrekte og om nødvendig oppdaterte (riktighet)
e) lagres slik at de registrerte kan identifiseres bare så lenge det er nødvendig (lagringsbegrensning)
f) behandles på en måte som sikrer tilstrekkelig sikkerhet (integritet og konfidensialitet)

Den behandlingsansvarlige skal kunne påvise at prinsippene overholdes (ansvarlighetsprinsippet).
""",
        content_en="""
## GDPR Article 5 - Principles relating to processing

Personal data shall be:
a) processed lawfully, fairly and in a transparent manner (lawfulness, fairness, transparency)
b) collected for specified, explicit and legitimate purposes (purpose limitation)
c) adequate, relevant and limited to what is necessary (data minimisation)
d) accurate and, where necessary, kept up to date (accuracy)
e) kept in a form which permits identification only as long as necessary (storage limitation)
f) processed in a manner that ensures appropriate security (integrity and confidentiality)

The controller shall be responsible for, and be able to demonstrate compliance (accountability).
""",
        article_refs=["GDPR Art. 5"]
    ),
    
    "art-6": GuidanceEntry(
        id="art-6",
        title="Lawfulness of processing",
        category="legal_basis",
        keywords=["consent", "contract", "legal obligation", "vital interests", 
                  "public interest", "legitimate interests", "legal basis"],
        content_no="""
## GDPR Artikkel 6 - Lovlighet av behandling

Behandling er bare lovlig dersom minst ett av følgende vilkår er oppfylt:
a) Samtykke - den registrerte har gitt samtykke til behandling
b) Kontrakt - behandlingen er nødvendig for å oppfylle en avtale
c) Rettslig forpliktelse - behandlingen er nødvendig for å oppfylle en rettslig forpliktelse
d) Vitale interesser - behandlingen er nødvendig for å verne den registrertes eller en annen persons vitale interesser
e) Offentlig interesse - behandlingen er nødvendig for å utføre en oppgave i allmennhetens interesse
f) Berettiget interesse - behandlingen er nødvendig for formål knyttet til den behandlingsansvarliges berettigede interesser
""",
        content_en="""
## GDPR Article 6 - Lawfulness of processing

Processing shall be lawful only if at least one of the following applies:
a) Consent - the data subject has given consent to the processing
b) Contract - processing is necessary for the performance of a contract
c) Legal obligation - processing is necessary for compliance with a legal obligation
d) Vital interests - processing is necessary to protect vital interests
e) Public interest - processing is necessary for the performance of a task carried out in the public interest
f) Legitimate interests - processing is necessary for the legitimate interests pursued by the controller
""",
        article_refs=["GDPR Art. 6"]
    ),
    
    "art-9": GuidanceEntry(
        id="art-9",
        title="Processing of special categories of personal data",
        category="special_categories",
        keywords=["sensitive data", "health data", "biometric", "genetic", "racial", 
                  "ethnic", "political", "religious", "sexual orientation", "trade union"],
        content_no="""
## GDPR Artikkel 9 - Behandling av særlige kategorier

Behandling av følgende kategorier er i utgangspunktet forbudt:
- Rasemessig eller etnisk opprinnelse
- Politisk oppfatning
- Religion eller filosofisk overbevisning
- Fagforeningsmedlemskap
- Genetiske opplysninger
- Biometriske opplysninger for identifikasjon
- Helseopplysninger
- Seksuelle forhold eller seksuell orientering

Unntak gjelder bl.a. ved uttrykkelig samtykke, arbeidsrettslige forpliktelser, 
vitale interesser, eller når opplysningene åpenbart er offentliggjort av den registrerte.
""",
        content_en="""
## GDPR Article 9 - Special categories of personal data

Processing of the following categories is prohibited by default:
- Racial or ethnic origin
- Political opinions
- Religious or philosophical beliefs
- Trade union membership
- Genetic data
- Biometric data for identification
- Health data
- Sex life or sexual orientation

Exceptions apply for explicit consent, employment obligations, vital interests,
or where data is manifestly made public by the data subject.
""",
        article_refs=["GDPR Art. 9"]
    ),
    
    "art-25": GuidanceEntry(
        id="art-25",
        title="Data protection by design and by default",
        category="design",
        keywords=["privacy by design", "privacy by default", "technical measures", 
                  "organisational measures", "pseudonymisation", "minimisation"],
        content_no="""
## GDPR Artikkel 25 - Innebygd personvern

### Innebygd personvern (Privacy by Design)
Den behandlingsansvarlige skal gjennomføre egnede tekniske og organisatoriske tiltak, 
som pseudonymisering, for å sikre at personvernprinsippene gjennomføres på en effektiv måte.

### Personvern som standardinnstilling (Privacy by Default)
Den behandlingsansvarlige skal gjennomføre egnede tekniske og organisatoriske tiltak 
for å sikre at bare personopplysninger som er nødvendige for hvert spesifikke formål, 
blir behandlet som standard.

### Tekniske tiltak inkluderer:
- Kryptering av data under lagring og overføring
- Pseudonymisering der det er hensiktsmessig
- Tilgangskontroll og autentisering
- Logging og revisjonsspor
- Automatisk sletting etter oppbevaringstid
""",
        content_en="""
## GDPR Article 25 - Data protection by design and by default

### Privacy by Design
The controller shall implement appropriate technical and organisational measures, 
such as pseudonymisation, designed to implement data protection principles effectively.

### Privacy by Default
The controller shall implement appropriate technical and organisational measures 
for ensuring that, by default, only personal data which are necessary for each 
specific purpose are processed.

### Technical measures include:
- Encryption of data at rest and in transit
- Pseudonymisation where appropriate
- Access control and authentication
- Logging and audit trails
- Automatic deletion after retention period
""",
        article_refs=["GDPR Art. 25"]
    ),
    
    "art-32": GuidanceEntry(
        id="art-32",
        title="Security of processing",
        category="security",
        keywords=["security", "encryption", "pseudonymisation", "confidentiality", 
                  "integrity", "availability", "resilience", "testing"],
        content_no="""
## GDPR Artikkel 32 - Behandlingssikkerhet

Den behandlingsansvarlige og databehandleren skal gjennomføre egnede tekniske og 
organisatoriske tiltak for å oppnå et sikkerhetsnivå som er egnet med hensyn til risikoen:

a) Pseudonymisering og kryptering av personopplysninger
b) Evne til å sikre vedvarende konfidensialitet, integritet, tilgjengelighet og robusthet
c) Evne til å gjenopprette tilgjengelighet og tilgang ved fysiske eller tekniske hendelser
d) Prosess for regelmessig testing, analysering og vurdering av sikkerhetstiltakene

Ved vurdering av sikkerhetsnivået skal det tas hensyn til risikoene ved behandling, 
særlig utilsiktet eller ulovlig tilintetgjøring, tap, endring, uautorisert utlevering 
av eller tilgang til personopplysninger.
""",
        content_en="""
## GDPR Article 32 - Security of processing

The controller and processor shall implement appropriate technical and organisational 
measures to ensure a level of security appropriate to the risk:

a) Pseudonymisation and encryption of personal data
b) Ability to ensure ongoing confidentiality, integrity, availability and resilience
c) Ability to restore availability and access in the event of incidents
d) Process for regularly testing, assessing and evaluating security measures

In assessing the appropriate level of security, account shall be taken of the risks 
presented by processing, in particular from accidental or unlawful destruction, loss, 
alteration, unauthorised disclosure of, or access to personal data.
""",
        article_refs=["GDPR Art. 32"]
    ),
    
    "art-35": GuidanceEntry(
        id="art-35",
        title="Data protection impact assessment",
        category="dpia",
        keywords=["DPIA", "impact assessment", "high risk", "systematic evaluation", 
                  "necessity", "proportionality", "risk assessment", "safeguards"],
        content_no="""
## GDPR Artikkel 35 - Vurdering av personvernkonsekvenser (DPIA)

### Når kreves DPIA?
En DPIA skal utføres når behandlingen sannsynligvis vil medføre høy risiko for 
fysiske personers rettigheter og friheter, særlig ved:
- Systematisk og omfattende evaluering av personlige aspekter (profilering)
- Behandling i stor skala av særlige kategorier eller straffedommer
- Systematisk overvåking av offentlig tilgjengelig område i stor skala

### DPIA skal inneholde:
a) Systematisk beskrivelse av behandlingsaktivitetene og formålene
b) Vurdering av om behandlingen er nødvendig og forholdsmessig
c) Vurdering av risikoene for de registrertes rettigheter og friheter
d) Tiltak for å håndtere risikoene, herunder garantier og sikkerhetstiltak

### Datatilsynet skal konsulteres dersom:
DPIA viser at behandlingen vil medføre høy risiko som ikke kan reduseres tilstrekkelig.
""",
        content_en="""
## GDPR Article 35 - Data Protection Impact Assessment (DPIA)

### When is DPIA required?
A DPIA shall be carried out where processing is likely to result in a high risk 
to the rights and freedoms of natural persons, in particular:
- Systematic and extensive evaluation of personal aspects (profiling)
- Processing on a large scale of special categories or criminal convictions
- Systematic monitoring of a publicly accessible area on a large scale

### DPIA shall contain:
a) Systematic description of the processing operations and purposes
b) Assessment of necessity and proportionality of the processing
c) Assessment of the risks to the rights and freedoms of data subjects
d) Measures to address the risks, including safeguards and security measures

### Supervisory authority consultation required when:
DPIA indicates that processing would result in high risk without mitigation.
""",
        article_refs=["GDPR Art. 35", "GDPR Art. 36"]
    ),
}


# Datatilsynet-specific guidance for Norwegian compliance
DATATILSYNET_GUIDANCE: dict[str, GuidanceEntry] = {
    "risk-methodology": GuidanceEntry(
        id="risk-methodology",
        title="Datatilsynet Risk Assessment Methodology",
        category="risk",
        keywords=["risk", "likelihood", "severity", "impact", "probability", 
                  "risk matrix", "risk score", "Datatilsynet"],
        content_no="""
## Datatilsynets risikovurderingsmetodikk

### Risikoformel
Risiko = Sannsynlighet x Alvorlighetsgrad x Datakänslighetsfaktor

### Sannsynlighetsnivåer (1-5)
1. Svært lav - Usannsynlig at det skjer
2. Lav - Kan skje, men lite sannsynlig
3. Middels - Kan skje
4. Høy - Vil sannsynligvis skje
5. Svært høy - Vil nesten sikkert skje

### Alvorlighetsgrad (1-5)
1. Ubetydelig - Minimal påvirkning på den registrerte
2. Lav - Begrenset påvirkning, lett å rette opp
3. Middels - Merkbar påvirkning på den registrerte
4. Høy - Betydelig skade eller ulempe
5. Svært høy - Alvorlig skade, irreversible konsekvenser

### Datakänslighetsfaktor
- Alminnelige personopplysninger: 1.0
- Sensitive personopplysninger: 1.5
- Særlige kategorier (Art. 9): 2.0

### Risikonivåer
- 1-4: Lav risiko (grønn)
- 5-12: Moderat risiko (gul)
- 13-25: Høy risiko (oransje)
- 26+: Svært høy risiko (rød) - Krever DPIA
""",
        content_en="""
## Datatilsynet Risk Assessment Methodology

### Risk Formula
Risk = Likelihood x Severity x Data Sensitivity Factor

### Likelihood Levels (1-5)
1. Very Low - Unlikely to occur
2. Low - Could happen but unlikely
3. Medium - May occur
4. High - Likely to occur
5. Very High - Almost certain to occur

### Severity Levels (1-5)
1. Negligible - Minimal impact on data subject
2. Low - Limited impact, easily remedied
3. Medium - Noticeable impact on data subject
4. High - Significant harm or inconvenience
5. Very High - Serious harm, irreversible consequences

### Data Sensitivity Factor
- Regular personal data: 1.0
- Sensitive personal data: 1.5
- Special categories (Art. 9): 2.0

### Risk Levels
- 1-4: Low risk (green)
- 5-12: Moderate risk (yellow)
- 13-25: High risk (orange)
- 26+: Very high risk (red) - DPIA required
""",
        article_refs=["Datatilsynet guidelines", "GDPR Art. 35"]
    ),
    
    "code-patterns": GuidanceEntry(
        id="code-patterns",
        title="Personal Data Code Patterns",
        category="technical",
        keywords=["code", "patterns", "personal data", "PII", "email", "phone", 
                  "name", "address", "IP", "cookies", "tracking"],
        content_no="""
## Personopplysninger i kode - Vanlige mønstre

### Direkte identifikatorer
- E-post: email, mail, e_post
- Telefon: phone, telefon, mobile, mobil
- Navn: name, navn, first_name, last_name, fornavn, etternavn
- Fødselsnummer: ssn, personnummer, fodselsnummer, national_id
- Adresse: address, adresse, street, gate, postnummer, zip

### Indirekte identifikatorer
- IP-adresse: ip_address, ip_addr, client_ip, remote_addr
- Enhets-ID: device_id, udid, imei
- Bruker-ID: user_id, bruker_id, customer_id
- Sesjons-ID: session_id, sesjon

### Sensitive data
- Helse: health, helse, diagnosis, diagnose, medical
- Biometri: biometric, fingerprint, face_id
- Lokasjon: location, lokasjon, gps, latitude, longitude

### Sporing og analyse
- Cookies: cookie, tracking_id, analytics
- Atferd: behavior, behaviour, clickstream, pageview
""",
        content_en="""
## Personal Data Code Patterns

### Direct identifiers
- Email: email, mail, e_post
- Phone: phone, telefon, mobile, mobil
- Name: name, navn, first_name, last_name, fornavn, etternavn
- National ID: ssn, personnummer, fodselsnummer, national_id
- Address: address, adresse, street, gate, postnummer, zip

### Indirect identifiers
- IP address: ip_address, ip_addr, client_ip, remote_addr
- Device ID: device_id, udid, imei
- User ID: user_id, bruker_id, customer_id
- Session ID: session_id, sesjon

### Sensitive data
- Health: health, helse, diagnosis, diagnose, medical
- Biometrics: biometric, fingerprint, face_id
- Location: location, lokasjon, gps, latitude, longitude

### Tracking and analytics
- Cookies: cookie, tracking_id, analytics
- Behavior: behavior, behaviour, clickstream, pageview
""",
        article_refs=["GDPR Art. 4", "GDPR Art. 9"]
    ),
    
    "safeguards": GuidanceEntry(
        id="safeguards",
        title="Technical and Organisational Safeguards",
        category="safeguards",
        keywords=["safeguards", "encryption", "access control", "logging", 
                  "pseudonymisation", "anonymisation", "retention", "deletion"],
        content_no="""
## Tekniske og organisatoriske tiltak

### Kryptering
- Krypter data under lagring (AES-256)
- Krypter data under overføring (TLS 1.3)
- Bruk sikker nøkkelhåndtering (HSM, Key Vault)

### Tilgangskontroll
- Implementer rollebasert tilgangskontroll (RBAC)
- Bruk minste privilegiums prinsipp
- Krev multifaktor-autentisering (MFA)
- Gjennomfør regelmessig tilgangsgjennomgang

### Logging og revisjon
- Logg all tilgang til personopplysninger
- Logg endringer og slettinger
- Oppbevar logger sikkert og uforanderlig
- Gjennomfør regelmessig logganalyse

### Pseudonymisering
- Erstatt direkte identifikatorer med pseudonymer
- Lagre nøkler separat fra data
- Vurder tokenisering for betalingsdata

### Dataminimering
- Samle bare nødvendige opplysninger
- Implementer automatisk sletting
- Definer og håndhev oppbevaringstider

### Sikkerhetstesting
- Gjennomfør regelmessige penetrasjonstester
- Utfør sårbarhetsskanning
- Test beredskapsplaner årlig
""",
        content_en="""
## Technical and Organisational Safeguards

### Encryption
- Encrypt data at rest (AES-256)
- Encrypt data in transit (TLS 1.3)
- Use secure key management (HSM, Key Vault)

### Access Control
- Implement role-based access control (RBAC)
- Apply principle of least privilege
- Require multi-factor authentication (MFA)
- Conduct regular access reviews

### Logging and Audit
- Log all access to personal data
- Log modifications and deletions
- Store logs securely and immutably
- Conduct regular log analysis

### Pseudonymisation
- Replace direct identifiers with pseudonyms
- Store keys separately from data
- Consider tokenisation for payment data

### Data Minimisation
- Collect only necessary data
- Implement automatic deletion
- Define and enforce retention periods

### Security Testing
- Conduct regular penetration tests
- Perform vulnerability scanning
- Test incident response plans annually
""",
        article_refs=["GDPR Art. 25", "GDPR Art. 32"]
    ),
}


def search_knowledge_base(
    query: str, 
    language: str = "en",
    max_results: int = 5
) -> list[dict[str, str]]:
    """
    Search the GDPR knowledge base using keyword matching.
    
    Args:
        query: Search query string
        language: 'no' for Norwegian, 'en' for English
        max_results: Maximum number of results to return
    
    Returns:
        List of matching guidance entries
    """
    query_lower = query.lower()
    query_words = set(query_lower.split())
    
    results: list[tuple[int, GuidanceEntry]] = []
    
    # Search all guidance entries
    all_entries = list(GDPR_ARTICLES.values()) + list(DATATILSYNET_GUIDANCE.values())
    
    for entry in all_entries:
        score = 0
        
        # Check title match
        if query_lower in entry.title.lower():
            score += 10
        
        # Check keyword matches
        for keyword in entry.keywords:
            if keyword.lower() in query_lower:
                score += 5
            elif any(word in keyword.lower() for word in query_words):
                score += 2
        
        # Check content match
        content = entry.content_no if language == "no" else entry.content_en
        for word in query_words:
            if len(word) > 3 and word in content.lower():
                score += 1
        
        if score > 0:
            results.append((score, entry))
    
    # Sort by score and return top results
    results.sort(key=lambda x: x[0], reverse=True)
    
    output = []
    for score, entry in results[:max_results]:
        content = entry.content_no if language == "no" else entry.content_en
        output.append({
            "id": entry.id,
            "title": entry.title,
            "category": entry.category,
            "content": content.strip(),
            "references": ", ".join(entry.article_refs),
            "relevance_score": score
        })
    
    return output


def get_all_guidance(language: str = "en") -> str:
    """Get all guidance content formatted as a single document."""
    sections = []
    
    # GDPR Articles
    sections.append("# GDPR Articles\n")
    for entry in GDPR_ARTICLES.values():
        content = entry.content_no if language == "no" else entry.content_en
        sections.append(content.strip())
    
    # Datatilsynet Guidance
    sections.append("\n# Datatilsynet Guidance\n")
    for entry in DATATILSYNET_GUIDANCE.values():
        content = entry.content_no if language == "no" else entry.content_en
        sections.append(content.strip())
    
    return "\n\n".join(sections)
