"""
GDPR Knowledge Base - Static guidance for DPIA assessments.

Contains Norwegian and English GDPR/Datatilsynet guidance for keyword search.
No ML required - uses simple text matching.
"""

from dataclasses import dataclass
from typing import Any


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
    "gdpr": GuidanceEntry(
        id="gdpr",
        title="General Data Protection Regulation (GDPR) - overview",
        category="eu_law",
        keywords=["gdpr", "personvernforordningen", "forordningen", "regulation",
                  "2016/679", "personvernforordning", "general data protection",
                  "chapter", "kapittel", "article overview"],
        content_no="""
## Personvernforordningen (GDPR) - oversikt

**Forordning:** (EU) 2016/679
**Gjeldende som norsk lov:** Ja - gjennom EOS-avtalen vedlegg XI nr. 5e og
personopplysningsloven § 1.
**Lovdata (full GDPR-tekst):** https://lovdata.no/dokument/NL/lov/2018-06-15-38/KAPITTEL_gdpr
**EUR-Lex:** https://lovdata.no/eu/32016r0679
**Tilsynsmyndighet:** Datatilsynet (https://www.datatilsynet.no)

### Struktur - hvor i forordningen finner du hva?
| Kapittel | Artikler | Innhold | Lovdata-lenke |
|----------|----------|---------|---------------|
| I | 1-4 | Alminnelige bestemmelser, definisjoner | /KAPITTEL_gdpr-1 |
| II | 5-11 | **Prinsipper** (lovlighet, dataminimering, retningslinjer) | /KAPITTEL_gdpr-2 |
| III | 12-23 | **Den registrertes rettigheter** (innsyn, sletting, art. 22) | /KAPITTEL_gdpr-3 |
| IV | 24-43 | **Behandlingsansvarlig og databehandler** (art. 25, 32, 35, 36) | /KAPITTEL_gdpr-4 |
| IV avsn. 2 | 32-34 | Personopplysningssikkerhet | /KAPITTEL_gdpr-4-2 |
| IV avsn. 3 | 35-36 | **DPIA og forhandsdrøfting** | /KAPITTEL_gdpr-4-3 |
| V | 44-50 | Overføring til tredjestater | /KAPITTEL_gdpr-5 |
| VI | 51-59 | Uavhengige tilsynsmyndigheter | /KAPITTEL_gdpr-6 |
| VII | 60-76 | Samarbeid og ensartet anvendelse | /KAPITTEL_gdpr-7 |
| VIII | 77-84 | Rettsmidler, ansvar og sanksjoner | /KAPITTEL_gdpr-8 |
| IX | 85-91 | Særlige behandlingssituasjoner | /KAPITTEL_gdpr-9 |
| X | 92-93 | Delegerte rettsakter | /KAPITTEL_gdpr-10 |
| XI | 94-99 | Sluttbestemmelser | /KAPITTEL_gdpr-11 |

Alle lenker bygger på:
https://lovdata.no/dokument/NL/lov/2018-06-15-38/<kapittel-id>

### De viktigste artiklene for en DPIA
- **Art. 5** - prinsipper for behandling (grunnlaget for all vurdering)
- **Art. 6** - rettslig grunnlag for behandlingen
- **Art. 9** - særlige kategorier (helse, biometri, religion, m.fl.)
- **Art. 22** - automatiserte individuelle avgjørelser og profilering
- **Art. 25** - innebygd personvern (privacy by design/by default)
- **Art. 32** - sikkerhet ved behandlingen
- **Art. 35** - vurdering av personvernkonsekvenser (**DPIA**) og når den er påkrevd
- **Art. 36** - forhandsdrøfting med Datatilsynet ved høy rest-risiko

### DPIA-kjernen (art. 35)
En DPIA kreves når behandlingen **sannsynligvis vil medføre høy risiko** for
fysiske personers rettigheter og friheter, særlig ved:
- systematisk og omfattende evaluering av personlige aspekter (profilering),
- behandling i stor skala av særlige kategorier (art. 9) eller straffedommer,
- systematisk overvåking av offentlig tilgjengelig område i stor skala.

Innholdet skal minst dekke: systematisk beskrivelse av behandlingen og formålene,
vurdering av nødvendighet og forholdsmessighet, vurdering av risiko for de
registrerte, og tiltak for å håndtere risikoene.

### Sanksjoner
Overtredelsesgebyr etter art. 83 - opptil 20 mill. EUR eller 4 % av global
omsetning. Datatilsynet kan ilegge offentlige myndigheter gebyr
(personopplysningsloven § 26).
""",
        content_en="""
## General Data Protection Regulation (GDPR) - overview

**Regulation:** (EU) 2016/679
**Applies as Norwegian law:** Yes - through the EEA Agreement Annex XI No. 5e and
personopplysningsloven § 1.
**Lovdata (full GDPR text):** https://lovdata.no/dokument/NL/lov/2018-06-15-38/KAPITTEL_gdpr
**EUR-Lex:** https://lovdata.no/eu/32016r0679
**Supervisory authority:** Datatilsynet (https://www.datatilsynet.no)

### Structure - where is what?
| Chapter | Articles | Content | Lovdata link |
|---------|----------|---------|--------------|
| I | 1-4 | General provisions, definitions | /KAPITTEL_gdpr-1 |
| II | 5-11 | **Principles** (lawfulness, minimisation, guidelines) | /KAPITTEL_gdpr-2 |
| III | 12-23 | **Rights of the data subject** (access, erasure, Art. 22) | /KAPITTEL_gdpr-3 |
| IV | 24-43 | **Controller and processor** (Art. 25, 32, 35, 36) | /KAPITTEL_gdpr-4 |
| IV s.2 | 32-34 | Security of processing | /KAPITTEL_gdpr-4-2 |
| IV s.3 | 35-36 | **DPIA and prior consultation** | /KAPITTEL_gdpr-4-3 |
| V | 44-50 | Transfers to third countries | /KAPITTEL_gdpr-5 |
| VI | 51-59 | Independent supervisory authorities | /KAPITTEL_gdpr-6 |
| VII | 60-76 | Cooperation and consistency | /KAPITTEL_gdpr-7 |
| VIII | 77-84 | Remedies, liability and penalties | /KAPITTEL_gdpr-8 |
| IX | 85-91 | Specific processing situations | /KAPITTEL_gdpr-9 |
| X | 92-93 | Delegated acts | /KAPITTEL_gdpr-10 |
| XI | 94-99 | Final provisions | /KAPITTEL_gdpr-11 |

All links are based on:
https://lovdata.no/dokument/NL/lov/2018-06-15-38/<chapter-id>

### The key articles for a DPIA
- **Art. 5** - principles relating to processing (basis for all assessment)
- **Art. 6** - lawfulness of processing (legal basis)
- **Art. 9** - special categories (health, biometrics, religion, etc.)
- **Art. 22** - automated individual decision-making and profiling
- **Art. 25** - data protection by design and by default
- **Art. 32** - security of processing
- **Art. 35** - data protection impact assessment (**DPIA**) and when it is required
- **Art. 36** - prior consultation with Datatilsynet for high residual risk

### The DPIA core (Art. 35)
A DPIA is required where processing is **likely to result in a high risk** to the
rights and freedoms of natural persons, in particular:
- systematic and extensive evaluation of personal aspects (profiling),
- large-scale processing of special categories (Art. 9) or criminal convictions,
- systematic monitoring of a publicly accessible area on a large scale.

The content must at minimum cover: a systematic description of the processing and
its purposes, an assessment of necessity and proportionality, an assessment of the
risks to data subjects, and the measures to address those risks.

### Penalties
Administrative fines under Art. 83 - up to EUR 20 million or 4 % of global
turnover. Datatilsynet may impose fines on public authorities
(personopplysningsloven § 26).
""",
        article_refs=["Regulation (EU) 2016/679 (GDPR)", "GDPR Art. 35", "GDPR Art. 36",
                      "personopplysningsloven § 1", "personopplysningsloven § 26"]
    ),

    "art-5": GuidanceEntry(
        id="art-5",
        title="Principles relating to processing of personal data",
        category="principles",
        keywords=["lawfulness", "fairness", "transparency", "purpose limitation", 
                  "data minimisation", "accuracy", "storage limitation", "integrity", 
                  "confidentiality", "accountability"],
        content_no="""
## GDPR Artikkel 5 - Prinsipper for behandling

**Lovdata:** https://lovdata.no/dokument/NL/lov/2018-06-15-38/KAPITTEL_gdpr-2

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

**Lovdata:** https://lovdata.no/dokument/NL/lov/2018-06-15-38/KAPITTEL_gdpr-2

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

**Lovdata:** https://lovdata.no/dokument/NL/lov/2018-06-15-38/KAPITTEL_gdpr-2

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

**Lovdata:** https://lovdata.no/dokument/NL/lov/2018-06-15-38/KAPITTEL_gdpr-4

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

**Lovdata:** https://lovdata.no/dokument/NL/lov/2018-06-15-38/KAPITTEL_gdpr-4-2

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

**Lovdata:** https://lovdata.no/dokument/NL/lov/2018-06-15-38/KAPITTEL_gdpr-4-3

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

    "art-22": GuidanceEntry(
        id="art-22",
        title="Automated individual decision-making, including profiling",
        category="rights",
        keywords=["automated decision", "profiling", "algorithmic", "AI decision",
                  "automatisert", "profilering", "GDPR Art. 22"],
        content_no="""
## GDPR Artikkel 22 - Automatiserte individuelle avgjorelser, herunder profilering

**Lovdata (norsk GDPR-tekst):** https://lovdata.no/dokument/NL/lov/2018-06-15-38/KAPITTEL_gdpr-3

### Artikkel 22 nr. 1
Den registrerte skal ha rett til ikke a vaere gjenstand for en avgjorelse som
utelukkende er basert pa automatisert behandling, herunder profilering, som har
rettsvirkning for eller pa tilsvarende mate i betydelig grad pavirker vedkommende.

### Artikkel 22 nr. 2 - Unntak
Nr. 1 far ikke anvendelse dersom avgjorelsen:
a) er nodvendig for a innga eller oppfylle en avtale mellom den registrerte og
   en behandlingsansvarlig,
b) er tillatt i henhold til unionsretten eller medlemsstatenes nasjonale rett
   som den behandlingsansvarlige er underlagt, og der det ogsa er fastsatt
   egnede tiltak for a verne den registrertes rettigheter, friheter og
   berettigede interesser, eller
c) er basert pa den registrertes uttrykkelige samtykke.

### Artikkel 22 nr. 3 - Tiltak
I tilfellene nevnt i nr. 2 bokstav a) og c) skal den behandlingsansvarlige
gjennomfore egnede tiltak for a verne den registrertes rettigheter og friheter
og berettigede interesser, i det minste retten til menneskelig inngripen fra
den behandlingsansvarlige, til a uttrykke sine synspunkter og til a bestride
avgjorelsen.

### Artikkel 22 nr. 4 - Saerlige kategorier
Avgjorelsene nevnt i nr. 2 skal ikke bygge pa saerlige kategorier av
personopplysninger nevnt i artikkel 9 nr. 1, med mindre artikkel 9 nr. 2
bokstav a) eller g) far anvendelse og det er innfort egnede tiltak for a verne
den registrertes rettigheter, friheter og berettigede interesser.

### Betydning for AI-systemer
- AI-systemer som tar automatiserte avgjorelser (f.eks. kredittvurdering,
  ansettelsesbeslutninger, forsikringspremier) ma ha rettslig grunnlag.
- Brukere ma informeres om at avgjorelsen er automatisert, den underliggende
  logikken, og forventede konsekvenser (Art. 13(2)(f), Art. 15(1)(h)).
- Mennesker ma kunne overstyre automatiserte avgjorelser.
- Profilering som pavirker enkeltpersoner i betydelig grad utloser DPIA-krav
  (Art. 35(3)(a)).
""",
        content_en="""
## GDPR Article 22 - Automated individual decision-making, including profiling

**Lovdata (Norwegian GDPR text):** https://lovdata.no/dokument/NL/lov/2018-06-15-38/KAPITTEL_gdpr-3

### Article 22(1)
The data subject shall have the right not to be subject to a decision based
solely on automated processing, including profiling, which produces legal
effects concerning him or her or similarly significantly affects him or her.

### Article 22(2) - Exceptions
Paragraph 1 shall not apply if the decision:
a) is necessary for entering into, or performance of, a contract between the
   data subject and a data controller;
b) is authorised by Union or Member State law to which the controller is
   subject and which also lays down suitable measures to safeguard the data
   subject's rights and freedoms and legitimate interests; or
c) is based on the data subject's explicit consent.

### Article 22(3) - Safeguards
In the cases referred to in points (a) and (c) of paragraph 2, the data
controller shall implement suitable measures to safeguard the data subject's
rights and freedoms and legitimate interests, at least the right to obtain
human intervention on the part of the controller, to express his or her point
of view and to contest the decision.

### Article 22(4) - Special categories
Decisions referred to in paragraph 2 shall not be based on special categories
of personal data referred to in Article 9(1), unless point (a) or (g) of
Article 9(2) applies and suitable measures to safeguard the data subject's
rights and freedoms and legitimate interests are in place.

### Significance for AI systems
- AI systems making automated decisions (e.g. credit scoring, employment
  decisions, insurance premiums) must have a legal basis.
- Users must be informed that the decision is automated, the underlying logic,
  and the envisaged consequences (Art. 13(2)(f), Art. 15(1)(h)).
- Humans must be able to override automated decisions.
- Profiling that significantly affects individuals triggers DPIA requirements
  (Art. 35(3)(a)).
""",
        article_refs=["GDPR Art. 22", "GDPR Art. 13(2)(f)", "GDPR Art. 15(1)(h)",
                      "GDPR Art. 35(3)(a)"]
    ),
}


# Norwegian legal sources and references
NORWEGIAN_LEGAL_SOURCES: dict[str, GuidanceEntry] = {
    "personopplysningsloven": GuidanceEntry(
        id="personopplysningsloven",
        title="Lov om behandling av personopplysninger (personopplysningsloven)",
        category="norwegian_law",
        keywords=["personopplysningsloven", "personvernloven", "norsk lov", "lovdata",
                  "personopplysninger", "norge", "norwegian law", "personal data act"],
        content_no="""
## Lov om behandling av personopplysninger (personopplysningsloven)

**Lovdata (full lovtekst):** https://lovdata.no/dokument/NL/lov/2018-06-15-38
**Kort-URL:** https://lovdata.no/lov/2018-06-15-38
**Ikrafttredelse:** 20. juli 2018
**Departement:** Justis- og beredskapsdepartementet
**EØS/EU:** Gjennomforer forordning (EU) 2016/679 (GDPR) i norsk rett

### Kapittel 1. Personvernforordningen

**§ 1. Gjennomforing av personvernforordningen**
EØS-avtalen vedlegg XI nr. 5e (forordning (EU) 2016/679) om vern av fysiske
personer i forbindelse med behandling av personopplysninger og om fri utveksling
av slike opplysninger (generell personvernforordning) gjelder som lov med de
tilpasningene som folger av vedlegg XI, protokoll 1 og avtalen for ovrig.

**Lenke:** https://lovdata.no/dokument/NL/lov/2018-06-15-38/KAPITTEL_1

### Kapittel 2. Lovens saklige og geografiske virkeomrade (§§ 2-4)

**§ 2. Saklig virkeomrade og forholdet til andre lover**
Loven og personvernforordningen gjelder ved helt eller delvis automatisert
behandling av personopplysninger og ved ikke-automatisert behandling av
personopplysninger som inngar i eller skal innga i et register.
Loven gjelder ikke for rent personlige eller familiemessige aktiviteter, eller
for saker som behandles i medhold av rettspleielovene.
Personvernforordningen gar i tilfelle konflikt foran bestemmelser i annen lov.

**Lenke:** https://lovdata.no/dokument/NL/lov/2018-06-15-38/KAPITTEL_2

**§ 3. Forholdet til ytrings- og informasjonsfriheten**
Sa langt det er nodvendig for utovelsen av retten til ytrings- og
informasjonsfrihet, gjelder ikke personvernforordningen og loven her ved
behandling av personopplysninger for journalistiske formal eller med henblikk
pa akademiske, kunstneriske eller litteraere ytringer.

**§ 4. Geografisk virkeomrade**
Loven gjelder for behandling av personopplysninger som utfores i forbindelse
med aktivitetene ved virksomheten til en behandlingsansvarlig eller en
databehandler i Norge, uavhengig av om behandlingen finner sted i EØS eller ikke.
Loven gjelder ogsa for behandling av personopplysninger om registrerte som
befinner seg i Norge, og som utfores av en behandlingsansvarlig eller
databehandler som ikke er etablert i EØS, dersom behandlingen er knyttet til
tilbud av varer eller tjenester eller monitorering av deres atferd.

### Kapittel 3. Utfyllende regler om behandling av personopplysninger (§§ 5-15)

**Lenke:** https://lovdata.no/dokument/NL/lov/2018-06-15-38/KAPITTEL_3

**§ 5. Barns samtykke i forbindelse med informasjonssamfunnstjenester**
Aldersgrensen er 13 ar for samtykke etter personvernforordningen artikkel 6
nr. 1 bokstav a i forbindelse med formal som nevnt i artikkel 8 nr. 1.

**§ 6. Behandling av saerlige kategorier av personopplysninger i arbeidsforhold**
Personopplysninger som nevnt i personvernforordningen artikkel 9 nr. 1 kan
behandles nar det er nodvendig for a gjennomfore arbeidsrettslige plikter
eller rettigheter.

**§ 7. Behandling av saerlige kategorier av personopplysninger etter tillatelse eller forskrift**
Datatilsynet kan i saerlige tilfeller gi tillatelse til a behandle
personopplysninger som nevnt i artikkel 9 nr. 1 dersom behandling er nodvendig
av hensyn til viktige allmenne interesser.

**§ 8. Behandling av personopplysninger for arkivformal i allmennhetens interesse, formal knyttet til vitenskapelig eller historisk forskning eller statistiske formal**
Personopplysninger kan behandles pa grunnlag av artikkel 6 nr. 1 bokstav e
dersom det er nodvendig for arkivformal i allmennhetens interesse, formal
knyttet til vitenskapelig eller historisk forskning eller statistiske formal.

**§ 9. Behandling av saerlige kategorier av personopplysninger uten samtykke for arkivformal i allmennhetens interesse, formal knyttet til vitenskapelig eller historisk forskning eller statistiske formal**
Personopplysninger som nevnt i artikkel 9 nr. 1 kan behandles uten samtykke
fra den registrerte dersom behandlingen er nodvendig for arkivformal i
allmennhetens interesse, formal knyttet til vitenskapelig eller historisk
forskning eller statistiske formal og samfunnets interesse i at behandlingen
finner sted, klart overstiger ulempene for den enkelte.
For behandling foretas, skal den behandlingsansvarlige radfore seg med
personvernombudet eller en annen som oppfyller vilkarene i artikkel 37 nr. 5 og 6.

**§ 10. Radforingsplikt for behandling av saerlige kategorier av personopplysninger for forskningsformal pa grunnlag av samtykke**
Radforingsplikten etter § 9 annet ledd gjelder tilsvarende nar
personopplysninger som nevnt i artikkel 9 nr. 1 skal behandles for
vitenskapelige eller historiske forskningsformal pa grunnlag av samtykke.

**§ 11. Behandling av personopplysninger om straffedommer og lovovertredelser mv.**
Artikkel 9 nr. 2 bokstav a og c til f samt §§ 6, 7 og 9 gjelder tilsvarende
for behandling av personopplysninger som nevnt i artikkel 10 som ikke utfores
under en offentlig myndighets kontroll. Omfattende registre over straffedommer
kan bare fores under en offentlig myndighets kontroll.

**§ 12. Bruk av fodselsnummer og andre entydige identifikasjonsmidler**
Fodselsnummer og andre entydige identifikasjonsmidler kan bare behandles nar
det er saklig behov for sikker identifisering og metoden er nodvendig for a
oppna slik identifisering.

**§ 12 a. Adgang for offentlige myndigheter til a utlevere personopplysninger i arbeidet mot arbeidslivskriminalitet**
Offentlige myndigheter kan utlevere personopplysninger til hverandre nar det
er nodvendig for a forebygge, avdekke, forhindre eller sanksjonere
arbeidslivskriminalitet. Gjelder ikke personopplysninger som nevnt i artikkel 9.

**§ 13. Forskrifter om overforing av personopplysninger til tredjestater eller internasjonale organisasjoner**
Kongen kan gi forskrift om overforing av personopplysninger til tredjestater
eller internasjonale organisasjoner.

**§ 14. Forskrifter om forhandsdrofting og forhandsgodkjenning**
Kongen kan gi forskrift om forhandsdrofting med Datatilsynet og om
forhandsgodkjenning fra Datatilsynet.

**§ 15. Forskrifter om gjennomforing av delegerte rettsakter og gjennomforingsrettsakter**
Kongen kan gi forskrift om gjennomforing av delegerte rettsakter og
gjennomforingsrettsakter.

### Kapittel 4. Unntak fra den registrertes rettigheter (§§ 16-17)

**Lenke:** https://lovdata.no/dokument/NL/lov/2018-06-15-38/KAPITTEL_4

### Kapittel 5. Personvernombud (§§ 18-19)

**Lenke:** https://lovdata.no/dokument/NL/lov/2018-06-15-38/KAPITTEL_5

### Kapittel 6. Tilsyn og klage (§§ 20-25)

**Lenke:** https://lovdata.no/dokument/NL/lov/2018-06-15-38/KAPITTEL_6

### Kapittel 7. Sanksjoner og tvangsmulkt (§§ 26-30)

**Lenke:** https://lovdata.no/dokument/NL/lov/2018-06-15-38/KAPITTEL_7

### Kapittel 8. Uekte kameraovervakingsutstyr mv. (§ 31)

**Lenke:** https://lovdata.no/dokument/NL/lov/2018-06-15-38/KAPITTEL_8

### Kapittel 9. Ikrafttredelse. Overgangsregler. Endringer i andre lover (§§ 32-34)

**Lenke:** https://lovdata.no/dokument/NL/lov/2018-06-15-38/KAPITTEL_9

### GDPR-forordningen (inkorporert i loven)

**Full GDPR-tekst pa Lovdata:** https://lovdata.no/dokument/NL/lov/2018-06-15-38/KAPITTEL_gdpr

- **Kapittel I (Art. 1-4):** Alminnelige bestemmelser
- **Kapittel II (Art. 5-11):** Prinsipper - https://lovdata.no/dokument/NL/lov/2018-06-15-38/KAPITTEL_gdpr-2
- **Kapittel III (Art. 12-23):** Den registrertes rettigheter - https://lovdata.no/dokument/NL/lov/2018-06-15-38/KAPITTEL_gdpr-3
- **Kapittel IV (Art. 24-43):** Behandlingsansvarlig og databehandler - https://lovdata.no/dokument/NL/lov/2018-06-15-38/KAPITTEL_gdpr-4
  - **Avsnitt 3 (Art. 35-36):** Vurdering av personvernkonsekvenser og forhandsdroftinger - https://lovdata.no/dokument/NL/lov/2018-06-15-38/KAPITTEL_gdpr-4-3
- **Kapittel V (Art. 44-50):** Overforing av personopplysninger til tredjestater
- **Kapittel VI (Art. 51-59):** Uavhengige tilsynsmyndigheter
- **Kapittel VII (Art. 60-76):** Samarbeid og ensartet anvendelse
- **Kapittel VIII (Art. 77-84):** Rettsmidler, ansvar og sanksjoner
- **Kapittel IX (Art. 85-91):** Bestemmelser om saerlige behandlingssituasjoner
- **Kapittel X (Art. 92-93):** Delegerte rettsakter og gjennomforingsrettsakter
- **Kapittel XI (Art. 94-99):** Sluttbestemmelser

### Saerlig om teknologi og AI
Loven gjelder for all automatisk behandling av personopplysninger, inkludert
AI-systemer, maskinlaeringsmodeller, algoritmisk beslutningstaking og store
datasamlinger (big data). Systemer som behandler personopplysninger i stor skala
eller bruker profilering kan kreve DPIA etter § 26 / GDPR art. 35.
""",
        content_en="""
## Norwegian Personal Data Act (personopplysningsloven)

**Lovdata (full text):** https://lovdata.no/dokument/NL/lov/2018-06-15-38
**Short URL:** https://lovdata.no/lov/2018-06-15-38
**Entry into force:** 20 July 2018
**Ministry:** Ministry of Justice and Public Security
**EEA/EU:** Implements Regulation (EU) 2016/679 (GDPR) in Norwegian law

### Chapter 1. The GDPR Regulation

**§ 1. Implementation of the GDPR**
EEA Agreement Annex XI No. 5e (Regulation (EU) 2016/679) on the protection of
natural persons with regard to the processing of personal data and on the free
movement of such data (General Data Protection Regulation) applies as law with
the adaptations following from Annex XI, Protocol 1 and the Agreement otherwise.

**Link:** https://lovdata.no/dokument/NL/lov/2018-06-15-38/KAPITTEL_1

### Chapter 2. Material and territorial scope (§§ 2-4)

**§ 2. Material scope and relationship to other legislation**
The Act and the GDPR apply to wholly or partly automated processing of personal
data and to non-automated processing of personal data which form part of or are
intended to form part of a filing system.
The Act does not apply to purely personal or household activities, or to matters
processed under the procedural laws.
The GDPR takes precedence over provisions in other legislation in case of conflict.

**Link:** https://lovdata.no/dokument/NL/lov/2018-06-15-38/KAPITTEL_2

**§ 3. Relationship to freedom of expression and information**
To the extent necessary for the exercise of the right to freedom of expression
and information, the GDPR and this Act do not apply to processing of personal
data for journalistic purposes or for academic, artistic or literary expression.

**§ 4. Territorial scope**
The Act applies to processing of personal data carried out in the context of the
activities of an establishment of a controller or processor in Norway, regardless
of whether the processing takes place in the EEA or not.
The Act also applies to processing of personal data of data subjects who are in
Norway by a controller or processor not established in the EEA, where the
processing relates to the offering of goods or services or the monitoring of
their behaviour.

### Chapter 3. Supplementary rules on processing of personal data (§§ 5-15)

**Link:** https://lovdata.no/dokument/NL/lov/2018-06-15-38/KAPITTEL_3

**§ 5. Children's consent in relation to information society services**
The age limit is 13 years for consent under GDPR Article 6(1)(a) in relation to
purposes referred to in Article 8(1).

**§ 6. Processing of special categories of personal data in employment**
Personal data referred to in GDPR Article 9(1) may be processed when necessary
to carry out employment law obligations or rights.

**§ 7. Processing of special categories of personal data by authorisation or regulation**
Datatilsynet may in special cases authorise processing of personal data referred
to in Article 9(1) if processing is necessary for reasons of important public interest.

**§ 8. Processing of personal data for archiving purposes in the public interest, scientific or historical research purposes or statistical purposes**
Personal data may be processed on the basis of Article 6(1)(e) if necessary for
archiving purposes in the public interest, scientific or historical research
purposes or statistical purposes.

**§ 9. Processing of special categories of personal data without consent for archiving purposes in the public interest, scientific or historical research purposes or statistical purposes**
Personal data referred to in Article 9(1) may be processed without the data
subject's consent if the processing is necessary for archiving purposes in the
public interest, scientific or historical research purposes or statistical
purposes and the interest of society in the processing taking place clearly
outweighs the disadvantages for the individual.
Before processing, the controller shall consult the data protection officer or
another person meeting the conditions of Article 37(5) and (6).

**§ 10. Consultation obligation before processing special categories of personal data for research purposes based on consent**
The consultation obligation under § 9(2) applies correspondingly when personal
data referred to in Article 9(1) is to be processed for scientific or historical
research purposes based on the data subject's consent.

**§ 11. Processing of personal data relating to criminal convictions and offences**
Article 9(2)(a) and (c) to (f) and §§ 6, 7 and 9 apply correspondingly to
processing of personal data referred to in Article 10 not carried out under the
control of a public authority. Comprehensive registers of criminal convictions
may only be kept under the control of a public authority.

**§ 12. Use of national identity numbers and other unique identifiers**
National identity numbers and other unique identifiers may only be processed
when there is an objective need for secure identification and the method is
necessary to achieve such identification.

**§ 12 a. Public authorities' right to disclose personal data in combating work-related crime**
Public authorities may disclose personal data to each other when necessary to
prevent, detect, prevent or sanction work-related crime. Does not apply to
personal data referred to in Article 9.

**§ 13. Regulations on transfer of personal data to third countries or international organisations**
The King may issue regulations on transfer of personal data to third countries
or international organisations.

**§ 14. Regulations on prior consultation and prior authorisation**
The King may issue regulations on prior consultation with Datatilsynet and on
prior authorisation from Datatilsynet.

**§ 15. Regulations on implementation of delegated acts and implementing acts**
The King may issue regulations on implementation of delegated acts and
implementing acts.

### Chapter 4. Exemptions from data subject rights (§§ 16-17)

**Link:** https://lovdata.no/dokument/NL/lov/2018-06-15-38/KAPITTEL_4

### Chapter 5. Data protection officer (§§ 18-19)

**Link:** https://lovdata.no/dokument/NL/lov/2018-06-15-38/KAPITTEL_5

### Chapter 6. Supervision and complaints (§§ 20-25)

**Link:** https://lovdata.no/dokument/NL/lov/2018-06-15-38/KAPITTEL_6

### Chapter 7. Sanctions and coercive fines (§§ 26-30)

**Link:** https://lovdata.no/dokument/NL/lov/2018-06-15-38/KAPITTEL_7

### Chapter 8. Fake camera surveillance equipment etc. (§ 31)

**Link:** https://lovdata.no/dokument/NL/lov/2018-06-15-38/KAPITTEL_8

### Chapter 9. Entry into force. Transitional rules. Amendments to other acts (§§ 32-34)

**Link:** https://lovdata.no/dokument/NL/lov/2018-06-15-38/KAPITTEL_9

### The GDPR Regulation (incorporated into the Act)

**Full GDPR text on Lovdata:** https://lovdata.no/dokument/NL/lov/2018-06-15-38/KAPITTEL_gdpr

- **Chapter I (Art. 1-4):** General provisions
- **Chapter II (Art. 5-11):** Principles - https://lovdata.no/dokument/NL/lov/2018-06-15-38/KAPITTEL_gdpr-2
- **Chapter III (Art. 12-23):** Rights of the data subject - https://lovdata.no/dokument/NL/lov/2018-06-15-38/KAPITTEL_gdpr-3
- **Chapter IV (Art. 24-43):** Controller and processor - https://lovdata.no/dokument/NL/lov/2018-06-15-38/KAPITTEL_gdpr-4
  - **Section 3 (Art. 35-36):** Data protection impact assessment and prior consultation - https://lovdata.no/dokument/NL/lov/2018-06-15-38/KAPITTEL_gdpr-4-3
- **Chapter V (Art. 44-50):** Transfers of personal data to third countries
- **Chapter VI (Art. 51-59):** Independent supervisory authorities
- **Chapter VII (Art. 60-76):** Cooperation and consistency
- **Chapter VIII (Art. 77-84):** Remedies, liability and penalties
- **Chapter IX (Art. 85-91):** Provisions relating to specific processing situations
- **Chapter X (Art. 92-93):** Delegated acts and implementing acts
- **Chapter XI (Art. 94-99):** Final provisions

### Technology and AI relevance
The Act applies to all automated processing of personal data, including AI systems,
machine learning models, algorithmic decision-making and big data. Systems that
process personal data on a large scale or use profiling may require a DPIA under
§ 26 / GDPR Art. 35.
""",
        article_refs=["Lov 15.06.2018 nr. 38 om behandling av personopplysninger",
                      "GDPR Art. 35", "Datatilsynet DPIA guidelines"]
    ),

    "ai-act-norway": GuidanceEntry(
        id="ai-act-norway",
        title="EU AI Act and Norwegian implementation",
        category="norwegian_law",
        keywords=["ai act", "ai-forordningen", "kunstig intelligens", "AI",
                  "regulation", "forordning", "high-risk AI", "forbudt AI",
                  "nkom", "KI-forordningen"],
        content_no="""
## EU AI Act / AI-forordningen (KI-forordningen)

**EU-forordning:** Regulation (EU) 2024/1689 (AI Act)
**Norsk kilde / veiledning:** https://nkom.no/ki/regulering/generell-informasjon
**Norsk implementering:** EØS-relevant; forventes tatt inn i EØS-avtalen og
implementert i norsk rett gjennom KI-loven (lov om kunstig intelligens).
Følg regjeringen.no, Nkom og Datatilsynet for oppdateringer.

### Bakgrunn og formål (Nkom)
- KI-forordningen bygger på det rettslige rammeverket «New Legislative Framework» (NLF).
- Den går lenger enn tradisjonelle produktsikkerhetsregelverk ved også å regulere
  risiko knyttet til samfunnspåvirkning, demokrati og individers grunnleggende rettigheter.
- Fire hovedmål i Artikkel 1 nr. 1:
  1. Forbedre det indre markedet
  2. Fremme menneskesentrert og pålitelig kunstig intelligens
  3. Sikre høyt beskyttelsesnivå mot skadelige effekter av KI-systemer for
     sikkerhet, helse og grunnleggende rettigheter
  4. Støtte innovasjon

### Risikobasert tilnærming
- **Uakseptabel risiko (Kapittel 2 - forbudt):**
  - Subliminale teknikker
  - Samfunnsmessig scoring (social scoring) av enkeltpersoner
  - Sanntids fjernbiometri i offentlig rom (med svært begrensede unntak)
- **Høy risiko (Kapittel 3):**
  - Kritisk infrastruktur, utdanning, ansettelse, arbeidsforhold
  - Tilgang til offentlige tjenester
  - Kredittvurdering, rettspleie, migrasjon, asyl, grensekontroll, rettshåndhevelse
- **Begrenset risiko (Kapittel 4):**
  - Chatbots, generativ AI med merking / åpenhetskrav
- **Minimal risiko:**
  - AI-spamfilter, anbefalingssystemer med lav påvirkning
  - Frivillige adferdsregler under utarbeidelse

### Krav til høyrisiko-AI
- Risikostyringssystem gjennom hele livssyklusen
- Datastyring og datakvalitet (inkludert personvern)
- Teknisk dokumentasjon
- Registrering og loggføring
- Gjennomsiktighet og informasjon til brukere
- Menneskelig tilsyn
- Nøyaktighet, robusthet og cybersikkerhet
- Samsvarsvurdering (conformity assessment) før markedsføring

### Forbudte praksiser
- Sosial scoring av enkeltpersoner
- Utdragelse av følelser i arbeidslivet og utdanning (med unntak)
- Biometrisk kategorisering av sensitive egenskaper
- Ulovlig manipulasjon eller utnyttelse av sårbarheter

### KI-modeller for generelle formål (GPAI)
- Særlige regler for de kraftigste KI-modellene.
- Se Nkom: https://nkom.no/ki/regulering/kraftige-modeller

### Personvern og DPIA
AI-systemer som behandler personopplysninger må følge GDPR/personopplysningsloven.
Høyrisiko-AI som behandler personopplysninger vil normalt kreve DPIA etter
GDPR art. 35 / personopplysningsloven § 26.
""",
        content_en="""
## EU AI Act (AI Regulation / KI-forordningen)

**EU Regulation:** Regulation (EU) 2024/1689 (AI Act)
**Norwegian source / guidance:** https://nkom.no/ki/regulering/generell-informasjon
**Norwegian implementation:** EEA-relevant; expected to be incorporated into the
EEA Agreement and implemented in Norwegian law through the Norwegian AI Act
(KI-loven). Monitor regjeringen.no, Nkom and Datatilsynet for updates.

### Background and purpose (Nkom)
- The AI Act builds on the "New Legislative Framework" (NLF).
- It goes beyond traditional product safety rules by also regulating risks to
  societal impact, democracy and individuals' fundamental rights.
- Four main objectives in Article 1(1):
  1. Improve the internal market
  2. Promote human-centric and trustworthy AI
  3. Ensure a high level of protection against harmful effects of AI systems on
     safety, health and fundamental rights
  4. Support innovation

### Risk-based approach
- **Unacceptable risk (Chapter 2 - prohibited):**
  - Subliminal techniques
  - Social scoring of individuals
  - Real-time remote biometric identification in public spaces (very limited exceptions)
- **High risk (Chapter 3):**
  - Critical infrastructure, education, employment, worker management
  - Access to essential public services
  - Credit scoring, administration of justice, migration, asylum, border control,
    law enforcement
- **Limited risk (Chapter 4):**
  - Chatbots, generative AI with transparency/labelling obligations
- **Minimal risk:**
  - AI spam filters, low-impact recommender systems
  - Voluntary codes of conduct under development

### High-risk AI requirements
- Risk management system throughout the lifecycle
- Data governance and data quality (including privacy)
- Technical documentation
- Record-keeping and logging
- Transparency and user information
- Human oversight
- Accuracy, robustness and cybersecurity
- Conformity assessment before market placement

### Prohibited practices
- Social scoring of individuals
- Emotion recognition in workplace and education (with exceptions)
- Biometric categorisation of sensitive characteristics
- Unlawful manipulation or exploitation of vulnerabilities

### General-purpose AI (GPAI) models
- Specific rules for the most powerful AI models.
- See Nkom: https://nkom.no/ki/regulering/kraftige-modeller

### Privacy and DPIA
AI systems that process personal data must comply with GDPR/personopplysningsloven.
High-risk AI processing personal data will normally require a DPIA under
GDPR Art. 35 / personopplysningsloven § 26.
""",
        article_refs=["Regulation (EU) 2024/1689", "Nkom AI Act guidance",
                      "GDPR Art. 35", "personopplysningsloven § 26"]
    ),

    "e-handelsloven": GuidanceEntry(
        id="e-handelsloven",
        title="Lov om elektronisk handel og andre informasjonssamfunnstjenester",
        category="norwegian_law",
        keywords=["e-handelsloven", "informasjonssamfunnstjenester", "plattform",
                  "intermediary", "nettsted", "e-commerce"],
        content_no="""
## Lov om elektronisk handel (e-handelsloven)

**Lovdata:** https://lovdata.no/dokument/NL/lov/2003-05-23-35

### Relevans for AI og teknologi
- Gjelder tilbydere av informasjonssamfunnstjenester, inkludert nettsteder,
  apper, plattformer og AI-tjenester som tilbys til brukere i Norge.
- Stillingskrav til informasjon om tjenesten, kommersiell kommunikasjon,
  kontrakter inngått elektronisk og ansvar for innhold.
- Plikt til å oppgi navn, adresse og kontaktopplysninger.
- Regler om urettmessig kommersiell praksis og villedende informasjon.

### Personvern
Selv om e-handelsloven primært regulerer handel, påvirker den personvern gjennom
krav til åpenhet, informasjon til brukere og vilkår for bruk av tjenester.
Personvernerklæring og informasjonsplikt etter GDPR/personopplysningsloven må
være lett tilgjengelig.
""",
        content_en="""
## Norwegian E-Commerce Act (e-handelsloven)

**Lovdata:** https://lovdata.no/dokument/NL/lov/2003-05-23-35

### Relevance for AI and technology
- Applies to providers of information society services, including websites,
  apps, platforms and AI services offered to users in Norway.
- Information requirements, commercial communications, electronic contracts
  and content liability rules.
- Obligation to provide name, address and contact details.
- Rules on unfair commercial practices and misleading information.

### Privacy
While the E-Commerce Act primarily regulates commerce, it affects privacy through
transparency, user information and terms-of-service requirements. Privacy notices
and GDPR/personopplysningsloven information duties must be easily accessible.
""",
        article_refs=["Lov 17.06.2022 nr. 83 om elektronisk handel",
                      "GDPR Art. 12-14"]
    ),

    "sikkerhetsloven": GuidanceEntry(
        id="sikkerhetsloven",
        title="Lov om nasjonal sikkerhet (sikkerhetsloven)",
        category="norwegian_law",
        keywords=["sikkerhetsloven", "nasjonal sikkerhet", "kritisk infrastruktur",
                  "IKT-sikkerhet", "sikkerhet", "digital sikkerhet"],
        content_no="""
## Lov om nasjonal sikkerhet (sikkerhetsloven)

**Lovdata:** https://lovdata.no/dokument/NL/lov/2018-06-01-24

### Relevans for personvern og teknologi
- Gjelder grunnleggende nasjonale funksjoner og kritisk infrastruktur.
- Kan pålegge virksomheter å gjennomføre sikkerhetstiltak for IKT-systemer.
- Personopplysninger i systemer som omfattes av loven kan ha strengere
  sikkerhetskrav enn ordinær GDPR-krav.
- Datatilsynet og Nasjonal sikkerhetsmyndighet (NSM) kan gi veiledere om
  sikkerhet og personvern.

### Praktisk betydning
Vurder om systemet behandler personopplysninger i kritisk infrastruktur eller
grunnleggende nasjonale funksjoner. Hvis ja, styrk sikkerhets- og beredskapsplaner
og samordn med relevante myndigheter.
""",
        content_en="""
## Norwegian National Security Act (sikkerhetsloven)

**Lovdata:** https://lovdata.no/dokument/NL/lov/2018-06-01-24

### Relevance for privacy and technology
- Applies to fundamental national functions and critical infrastructure.
- May require organisations to implement security measures for ICT systems.
- Personal data in systems covered by the Act may be subject to stricter
  security requirements than ordinary GDPR requirements.
- Datatilsynet and the Norwegian National Security Authority (NSM) issue
  guidance on security and privacy.

### Practical significance
Assess whether the system processes personal data in critical infrastructure or
fundamental national functions. If so, strengthen security and contingency plans
and coordinate with relevant authorities.
""",
        article_refs=["Lov 01.06.2018 nr. 4 om nasjonal sikkerhet",
                      "GDPR Art. 32"]
    ),

    "datatilsynet-ai": GuidanceEntry(
        id="datatilsynet-ai",
        title="Datatilsynet - kunstig intelligens og personvern",
        category="norwegian_law",
        keywords=["datatilsynet", "kunstig intelligens", "KI", "AI", "maskinlæring",
                  "algoritmer", "automatisert", "profilering"],
        content_no="""
## Datatilsynets veiledning om kunstig intelligens og personvern

**Kilde:** Datatilsynet (datatilsynet.no) - søk etter "kunstig intelligens"

### Viktige prinsipper
1. **Lovlighet, rettferdighet og åpenhet**
   - Dokumenter behandlingsgrunnlaget for all personopplysningsbehandling i AI-systemer.
   - Informér brukere om at AI benyttes og hvordan det påvirker dem.

2. **Formålsbegrensning**
   - Ikke gjenbruk personopplysninger til nye AI-formål uten nytt grunnlag.
   - Definer tydelig formål med modelltrening og inferens.

3. **Dataminimering**
   - Treng modeller på minst mulig data.
   - Vurder syntetiske data, differensial privacy og federated learning.

4. **Riktighet**
   - Sørg for datakvalitet og unngå skjevheter (bias).
   - Etabler prosedyrer for å oppdage og rette feil.

5. **Lagringsbegrensning**
   - Slett treningsdata når de ikke lenger er nødvendige.
   - Vurder om modellparametre kan anses som personopplysninger.

6. **Integritet og konfidensialitet**
   - Krypter data og modeller.
   - Begrens tilgang til treningsdata, modellvekter og prompt-logger.

7. **Innebygd personvern og personvern som standard**
   - Bygg personvern inn i AI-livssyklusen.
   - Deaktiver som standard innsamling av data til modellforbedring.

8. **Automatisert individuell beslutning (GDPR art. 22)**
   - Personer har rett til ikke å være gjenstand for en utelukkende automatisk
     beslutning med rettsvirkning eller tilsvarende betydelig påvirkning.
   - Unntak gjelder bl.a. samtykke, kontrakt og rettslig forpliktelse.
   - Sørg for menneskelig inngripen, rett til å uttrykke synspunkt og anke.

### DPIA for AI
Datatilsynet anbefaler DPIA for AI-systemer som:
- behandler personopplysninger i stor skala,
- bruker profilering eller automatisert beslutningstaking,
- behandler sensitive eller særlige kategorier av personopplysninger,
- kan føre til diskriminering eller andre samfunnsmessige risikoer.
""",
        content_en="""
## Datatilsynet guidance on artificial intelligence and privacy

**Source:** Datatilsynet (datatilsynet.no) - search for "kunstig intelligens"

### Key principles
1. **Lawfulness, fairness and transparency**
   - Document the legal basis for all personal data processing in AI systems.
   - Inform users that AI is used and how it affects them.

2. **Purpose limitation**
   - Do not reuse personal data for new AI purposes without a new basis.
   - Define clear purposes for model training and inference.

3. **Data minimisation**
   - Train models on the least data possible.
   - Consider synthetic data, differential privacy and federated learning.

4. **Accuracy**
   - Ensure data quality and avoid bias.
   - Establish procedures to detect and correct errors.

5. **Storage limitation**
   - Delete training data when no longer needed.
   - Consider whether model parameters may be personal data.

6. **Integrity and confidentiality**
   - Encrypt data and models.
   - Restrict access to training data, model weights and prompt logs.

7. **Privacy by design and by default**
   - Build privacy into the AI lifecycle.
   - Disable by default any data collection for model improvement.

8. **Automated individual decision-making (GDPR Art. 22)**
   - Individuals have the right not to be subject to solely automated decisions
     with legal or similarly significant effects.
   - Exceptions include consent, contract and legal obligation.
   - Ensure human intervention, right to express views and contest decisions.

### DPIA for AI
Datatilsynet recommends a DPIA for AI systems that:
- process personal data on a large scale,
- use profiling or automated decision-making,
- process sensitive or special categories of personal data,
- may lead to discrimination or other societal risks.
""",
        article_refs=["Datatilsynet AI guidance", "GDPR Art. 22", "GDPR Art. 35",
                      "personopplysningsloven § 26"]
    ),

    "eprivacy": GuidanceEntry(
        id="eprivacy",
        title="ePrivacy Directive (Cookie Law) / ekomloven",
        category="norwegian_law",
        keywords=["eprivacy", "cookies", "informasjonskapsler", "tracking", "sporing",
                  "marketing", "markedsforing", "ekomloven", "consent", "samtykke"],
        content_no="""
## ePrivacy-direktivet / ekomloven (informasjonskapsler)

**ePrivacy-direktivet:** Direktiv 2002/58/EF
**Norsk gjennomforing:** ekomloven og ekomforskriften
**Datatilsynet veiledning:** https://www.datatilsynet.no/regelverk-og-verktoy/lover-og-regler/

### Hovedregel: samtykke for lagring pa brukerens utstyr
Det er forbudt a lagre informasjon pa eller hente informasjon ut fra en brukers
kommunikasjonsutstyr (PC, mobil, nettbrett) uten at brukeren har fatt klar og
fullstendig informasjon om formalet og har samtykket til det.

Dette gjelder:
- HTTP-cookies (bade forste- og tredjeparts)
- Local Storage / Session Storage
- Web beacons, pixler og klar-1x1-GIF-er
- Fingerprinting (lerret, enhets- og fontavtrykk)
- Andre identifikatorer som lagres lokalt

### Unntak: strengt nodvendige informasjonskapsler
Samtykke er IKKE nodvendig dersom lagring/tilgang er strengt nodvendig for:
- a levere en tjeneste uttrykkelig bestilt av brukeren (f.eks. handlekurv,
  innlogging, sikkerhets-token, belastningsfordeling)
- overforing av kommunikasjon

Merk: analyse-, statistikk- og markedsforingscookies er ikke strengt nodvendige
selv om de er vanlige. De krever samtykke.

### Krav til samtykke
- Aktivt samtykke (ikke forhändsavkryssede bokser, ikke bare "fortsett a bruke")
- Like enkelt a avsla som a samtykke
- Granulert (per formal / per leverandor)
- Kan trekkes tilbake like enkelt som det ble gitt
- Dokumenterbart

### Forholdet til GDPR
- ePrivacy gjelder for tilgangen til utstyr; GDPR gjelder den videre behandlingen
  av personopplysninger.
- Begge regelverk gjelder samtidig — et cookie-samtykke er ogsa
  GDPR-behandlingsgrunnlag (Art. 6 (1)(a)) for sporingen.
- Tredjeparts-cookies deler data med leverandorer — dokumenter
  databehandleravtaler og overforingsgrunnlag (GDPR kap. V).

### Relevans for DPIA
Prosjekter som bruker sporingscookies, markedsforings-pixler eller
fingerprinting ma:
- beskrive dette i dataflyten,
- dokumentere samtykke-innhenting,
- vurdere risiko for den registrerte (sporing, profilering),
- sikre at samtykke kan trekkes tilbake.
""",
        content_en="""
## ePrivacy Directive (Cookie Law)

**ePrivacy Directive:** Directive 2002/58/EC
**Norwegian implementation:** ekomloven and ekomforskriften
**Datatilsynet guidance:** https://www.datatilsynet.no/regelverk-og-verktoy/lover-og-regler/

### Main rule: consent for storing on the user's device
Storing information on, or gaining access to information stored in, a user's
terminal equipment (PC, mobile, tablet) is prohibited unless the user has been
provided with clear and comprehensive information about the purpose and has
given consent.

This covers:
- HTTP cookies (both first-party and third-party)
- Local Storage / Session Storage
- Web beacons, pixels and clear 1x1 GIFs
- Fingerprinting (canvas, device and font fingerprints)
- Other locally stored identifiers

### Exception: strictly necessary cookies
Consent is NOT required where storage/access is strictly necessary for:
- providing a service explicitly requested by the user (e.g. shopping cart,
  login, security token, load balancing)
- transmission of communication

Note: analytics, statistics and marketing cookies are not strictly necessary
even though they may be common. They require consent.

### Consent requirements
- Active consent (no pre-ticked boxes, no "continue browsing" as consent)
- As easy to refuse as to accept
- Granular (per purpose / per vendor)
- Withdrawable as easily as given
- Demonstrable

### Relationship to GDPR
- ePrivacy governs access to the device; GDPR governs the subsequent processing
  of personal data.
- Both apply simultaneously — cookie consent is also a GDPR legal basis
  (Art. 6(1)(a)) for the tracking.
- Third-party cookies share data with vendors — document data processing
  agreements and transfer grounds (GDPR Chapter V).

### Relevance for DPIA
Projects using tracking cookies, marketing pixels or fingerprinting must:
- describe this in the data flow,
- document consent collection,
- assess risk to the data subject (tracking, profiling),
- ensure consent can be withdrawn.
""",
        article_refs=["ePrivacy Directive 2002/58/EC", "ekomloven", "GDPR Art. 6(1)(a)"]
    ),

    "helsepersonelloven": GuidanceEntry(
        id="helsepersonelloven",
        title="Helsepersonelloven (Health Personnel Act)",
        category="norwegian_law",
        keywords=["helsepersonelloven", "helse", "health", "pasient", "patient",
                  "taushetsplikt", "confidentiality", "journal", "helsedata"],
        content_no="""
## Helsepersonelloven (lov 1999-07-02 nr. 64)

**Lovdata:** https://lovdata.no/dokument/NL/lov/1999-07-02-64

### Saerlige krav til helseopplysninger
- **Streng taushetsplikt** for alle som yter helsehjelp (§ 21). Brudd kan
  straffes.
- Behandling av helseopplysninger krever spesifikt rettslig grunnlag i tillegg
  til GDPR (art. 6 og art. 9 nr. 2 h).
- **Journalforingsplikt** (§ 39-40) — helsehjelp skal dokumenteres i pasientjournal.
- Krav til **tilgangskontroll** — bare personell med tjenstlig behov skal ha
  tilgang.
- **Deling av helseopplysninger** krever som hovedregel samtykke eller lovhjemmel.
- Opplysninger kan ikke brukes til andre formal enn de er innhentet for.

### Forholdet til personopplysningsloven
Helsepersonelloven utfyller personopplysningsloven/gdpr. Ved konflikt gar
personopplysningsloven foran (§ 2), men helsepersonellovens taushetsplikt
og journalplikter gjelder i tillegg.

### Relevans for DPIA
Prosjekter som behandler pasientopplysninger eller helsedata ma:
- identifisere grunnlaget BADE etter GDPR art. 9 og helsepersonelloven,
- dokumentere tilgangskontroll og tjenstlig behov,
- sikre at taushetsplikt handheves teknisk og organisatorisk,
- vurdere om det er journalplikt eller meldeplikt.
""",
        content_en="""
## Health Personnel Act (Helsepersonelloven)

**Lovdata:** https://lovdata.no/dokument/NL/lov/1999-07-02-64

### Special requirements for health data
- **Strict confidentiality** for everyone providing health care (§ 21). Breach
  may be punishable.
- Processing of health data requires a specific legal basis in addition to the
  GDPR (Art. 6 and Art. 9(2)(h)).
- **Record-keeping duty** (§§ 39-40) — health care must be documented in the
  patient record.
- **Access control** requirements — only personnel with a work-related need may
  have access.
- **Sharing of health data** generally requires consent or statutory authority.
- Data may not be used for purposes other than those for which it was collected.

### Relationship to the Personal Data Act
The Health Personnel Act supplements the Personal Data Act/GDPR. In case of
conflict, the Personal Data Act takes precedence (§ 2), but the confidentiality
and record-keeping duties of the Health Personnel Act apply in addition.

### Relevance for DPIA
Projects processing patient data or health data must:
- identify the basis under BOTH GDPR Art. 9 and the Health Personnel Act,
- document access control and work-related need,
- ensure confidentiality is enforced technically and organisationally,
- assess whether there is a record-keeping or reporting duty.
""",
        article_refs=["Helsepersonelloven §§ 21, 39-40", "GDPR Art. 9(2)(h)",
                      "personopplysningsloven"]
    ),

    "finanstilsynet": GuidanceEntry(
        id="finanstilsynet",
        title="Financial sector regulation (Finanstilsynet)",
        category="norwegian_law",
        keywords=["finanstilsynet", "finance", "bank", "forsikring", "insurance",
                  "kredittvurdering", "credit scoring", "IKT-forskrift", "fintech"],
        content_no="""
## Finansielle reguleringer (Finanstilsynet)

**Finanstilsynet:** https://www.finanstilsynet.no
**IKT-forskriften:** forskrift om bruk av informasjons- og
kommunikasjonsteknologi (IKT-forskriften)

### Viktige krav for fintech og finans
- **IKT-forskriften** — krav til risikostyring, driftssikkerhet, beredskap,
  hendelseshandtering og utkontraktering for finansforetak.
- **Sterk kundegodkjenning (SCA)** og BankID for tilgang til finansielle data.
- **Særskilte regler for kredittvurdering** — automatiserte avgjorelser om
  kredittverdighet kan omfattes av GDPR art. 22 (rett til menneskelig inngripen).
- **Krav til sporbarhet og logging** av transaksjoner og tilgang.
- **Meldeplikt** ved alvorlige IKT-hendelser til Finanstilsynet.

### Forholdet til GDPR
Finansregelverket kommer I TILLEGG til GDPR:
- personopplysninger i finanssektoren er ofte sensitive
  (okonomiske forhold, betalingshistorikk),
- profilering og kredittscoring utloser GDPR art. 22 og DPIA-krav,
- utkontraktering krever databehandleravtale (GDPR art. 28) OG
  IKT-forskriftens krav.

### Relevans for DPIA
Fintech-prosjekter ma:
- vurdere om automatisk kredittvurdering folger GDPR art. 22,
- dokumentere driftssikkerhet og beredskap (IKT-forskriften),
- sikre sterk autentisering (BankID),
- vurdere om prosjektet er meldepliktig til Finanstilsynet.
""",
        content_en="""
## Financial sector regulation (Finanstilsynet)

**Finanstilsynet (Norwegian FSA):** https://www.finanstilsynet.no
**ICT Regulation:** forskrift om bruk av informasjons- og
kommunikasjonsteknologi (IKT-forskriften)

### Key requirements for fintech and finance
- **ICT Regulation** — requirements for risk management, operational
  resilience, contingency, incident handling and outsourcing for financial
  undertakings.
- **Strong Customer Authentication (SCA)** and BankID for access to financial data.
- **Special rules for credit scoring** — automated creditworthiness decisions
  may fall under GDPR Art. 22 (right to human intervention).
- **Traceability and logging** requirements for transactions and access.
- **Reporting duty** for serious ICT incidents to Finanstilsynet.

### Relationship to GDPR
Financial regulation applies IN ADDITION to the GDPR:
- personal data in the financial sector is often sensitive
  (financial circumstances, payment history),
- profiling and credit scoring trigger GDPR Art. 22 and DPIA requirements,
- outsourcing requires a data processing agreement (GDPR Art. 28) AND the
  requirements of the ICT Regulation.

### Relevance for DPIA
Fintech projects must:
- assess whether automated credit scoring complies with GDPR Art. 22,
- document operational resilience and contingency (ICT Regulation),
- ensure strong authentication (BankID),
- assess whether the project must report to Finanstilsynet.
""",
        article_refs=["IKT-forskriften", "GDPR Art. 22", "GDPR Art. 28"]
    ),

    "eu-data-act": GuidanceEntry(
        id="eu-data-act",
        title="EU Data Act and Data Governance Act",
        category="eu_law",
        keywords=["data act", "data governance act", "dga", "data sharing", "datadeling",
                  "cloud switching", "iot", "internett of things", "databehandling"],
        content_no="""
## EUs dataforordninger (Data Act og Data Governance Act)

**Data Governance Act:** Forordning (EU) 2022/868
**Data Act:** Forordning (EU) 2023/2854
**Norsk status:** EOS-relevante; implementeres i norsk rett via EOS-avtalen.
Folg regjeringen.no for oppdatert status.

### Data Governance Act (DGA)
- Legger til rette for viderebruk av beskyttede offentlige data.
- Regulerer «datadelingsformidlere» (data intermediation services) som ma
  registreres og oppfylle krav om noytralitet.
- Fremmer frivillig datadeling for allmenne formal (data altruism).
- Skaper rammer for sikker viderebruk uten a krenke personvern.

### Data Act
- **Rett til tilgang til data fra oppkoblede produkter (IoT)** — brukere har
  rett til a fa tilgang til data de selv genererer.
- **Skybytte (cloud switching)** — legger til rette for a bytte
  skyleverandor uten urimelige hindringer.
- **Regler mot urimelige kontraktsvilkår** i datadelingsavtaler.
- **Tilgang for offentlige myndigheter** til data i unntakssituasjoner.
- **Krav til interoperabilitet** for databehandlingstjenester.

### Forholdet til GDPR
- Data Act/DGA erstatter ikke GDPR. Personopplysninger behandles fortsatt etter
  GDPR, og det ma vaere rettslig grunnlag for delingen.
- Data Act gir rettigheter til data, men ikke rett til a dele personopplysninger
  uten GDPR-grunnlag.
- Ved IoT-delinq ma man skille mellom tekniske data (ikke-personopplysninger)
  og personopplysninger (GDPR).

### Relevans for DPIA
Prosjekter som omfatter IoT, datadeling eller skybytte ma:
- avklare om Data Act/DGA gir brukere nye datatilgangsrettigheter,
- sikre at datadeling av personopplysninger har GDPR-grunnlag,
- dokumentere interoperabilitet og overforingsmekanismer,
- vurdere om prosjektet er en «datadelingsformidler» (DGA-registrering).
""",
        content_en="""
## EU Data Regulations (Data Act and Data Governance Act)

**Data Governance Act:** Regulation (EU) 2022/868
**Data Act:** Regulation (EU) 2023/2854
**Norwegian status:** EEA-relevant; implemented through the EEA Agreement.
Monitor regjeringen.no for current status.

### Data Governance Act (DGA)
- Facilitates reuse of protected public-sector data.
- Regulates "data intermediation services", which must be registered and meet
  neutrality requirements.
- Promotes voluntary data sharing for public-interest purposes (data altruism).
- Creates frameworks for safe reuse without infringing privacy.

### Data Act
- **Right of access to data from connected products (IoT)** — users have the
  right to access data they themselves generate.
- **Cloud switching** — facilitates switching cloud providers without
  unreasonable obstacles.
- **Rules against unfair contract terms** in data-sharing agreements.
- **Access for public authorities** to data in exceptional situations.
- **Interoperability requirements** for data processing services.

### Relationship to GDPR
- The Data Act/DGA do not replace the GDPR. Personal data is still processed
  under the GDPR, and there must be a legal basis for sharing.
- The Data Act grants rights to data, but not the right to share personal data
  without a GDPR basis.
- For IoT sharing, distinguish between technical data (non-personal) and
  personal data (GDPR).

### Relevance for DPIA
Projects involving IoT, data sharing or cloud switching must:
- clarify whether the Data Act/DGA grant users new data-access rights,
- ensure that sharing of personal data has a GDPR basis,
- document interoperability and transfer mechanisms,
- assess whether the project is a "data intermediation service" (DGA registration).
""",
        article_refs=["Regulation (EU) 2023/2854 (Data Act)",
                      "Regulation (EU) 2022/868 (DGA)", "GDPR"]
    ),

    "eidas": GuidanceEntry(
        id="eidas",
        title="eIDAS - electronic identification and trust services",
        category="eu_law",
        keywords=["eidas", "eID", "elektronisk identifikasjon", "tillitstjenester",
                  "trust services", "elektronisk signatur", "e-signature",
                  "bankid", "minid", "qualified signature", "kvalifisert signatur",
                  "lov om elektroniske tillitstjenester", "tillitsliste", "wallet",
                  "eidas 2", "digital identity"],
        content_no="""
## eIDAS - elektronisk identifikasjon og tillitstjenester

**eIDAS 1:** Forordning (EU) nr. 910/2014
**eIDAS 2:** Forordning (EU) 2024/1183 (utvider med EU Digital Identity Wallet)
**Lovdata (eIDAS 1 i EOS-avtalen):** https://lovdata.no/eu/32014r0910
**Norsk lov:** Lov om elektroniske tillitstjenester (LOV-2018-06-15-44)
  https://lovdata.no/dokument/NL/lov/2018-06-15-44

### Hva er eIDAS?
eIDAS etablerer et felles EOS-rammeverk for:
- **Elektronisk identifikasjon (eID)** - grensekryssende anerkjennelse av
  nasjonale eID-ordninger (f.eks. ID-porten/MinID, BankID).
- **Tillitstjenester** - elektronisk signatur, segl, tidsstempel, registrert
  levering, nettsideautentisering.
- **Tillitsnivaer** - lav, betydelig (substantial) og hoy. Offentlige
  myndigheter ma akseptere eID paa betydelig/hoyt niva.

### Norsk gjennomforing
- **Lov om elektroniske tillitstjenester** (2018) gjennomforer eIDAS 1 i norsk
  rett. Loven opphevet den gamle loven om elektronisk signatur (2001).
- **Tilsynsmyndighet og tillitsliste:** Nkom (Nasjonal kommunikasjonsmyndighet)
  forer tilsyn og publiserer Norges tillitsliste.
- **eIDAS 2 / KI-loven:** eIDAS 2 er EOS-relevant og forventes gjennomfort i
  norsk rett. EU Digital Identity Wallet skal kunne brukes av alle borgere og
  virksomheter i EOS.

### Tillitstjenester og personvern - DPIA-relevans
- **eID behandler identitetsdata.** Bruk av eID i en tjeneste betyr behandling av
  personopplysninger; vurder behandlingsgrunnlag, dataminimering og hvilke
  attributter som faktisk overfores.
- **Kvalifiserte tillitstjenester** har strenge krav til sikkerhet og
  sporbarhet. Tilbyder ma vaere registrert og sta pa tillitslisten.
- **Identitetsattributter:** Overfor bare de attributtene tjenesten trenger
  (dataminimering, GDPR art. 5(1)(c)). Unnga a motta fodselsnummer nar
  sektor-spesifikk identifikator er nok.
- **Logging av innlogginger** er ofte personopplysninger. Definér
  oppbevaringstid og tilgang (GDPR art. 32).
- **eIDAS og GDPR gjelder samtidig.** eIDAS regulerer identifikasjonen og
  tillitstjenesten; GDPR regulerer personopplysningene som behandles.

### Krav til offentlige tjenester i Norge
- Offentlige virksomheter skal tilby innlogging med eID paa **hoyt** niva der
  det er nodvendig for a beskytte personopplysninger.
- **Digitaliseringsdirektoratet (Digdir)** forvalter ID-porten og
  felleslosninger; sjekk krav til autentiseringsniva og attributt-utveksling.
- **Folkeregisteret:** Utstedere av elektroniske identitetsbevis kan innhente
  opplysninger fra Folkeregisteret etter loven § 1a.
""",
        content_en="""
## eIDAS - electronic identification and trust services

**eIDAS 1:** Regulation (EU) No 910/2014
**eIDAS 2:** Regulation (EU) 2024/1183 (adds the EU Digital Identity Wallet)
**Lovdata (eIDAS 1 in the EEA Agreement):** https://lovdata.no/eu/32014r0910
**Norwegian Act:** Lov om elektroniske tillitstjenester (LOV-2018-06-15-44)
  https://lovdata.no/dokument/NL/lov/2018-06-15-44

### What is eIDAS?
eIDAS establishes a common EEA framework for:
- **Electronic identification (eID)** - cross-border recognition of national
  eID schemes (e.g. ID-porten/MinID, BankID).
- **Trust services** - electronic signatures, seals, timestamps, registered
  delivery, website authentication.
- **Levels of assurance** - low, substantial and high. Public authorities must
  accept eID at substantial/high level.

### Norwegian implementation
- The **Act on Electronic Trust Services** (2018) implements eIDAS 1 in
  Norwegian law. It repealed the old 2001 Electronic Signature Act.
- **Supervisory authority and trust list:** Nkom maintains the Norwegian trust
  list and supervises providers.
- **eIDAS 2:** EEA-relevant; expected to be implemented in Norwegian law. The
  EU Digital Identity Wallet will be usable by all EEA citizens and businesses.

### Trust services and privacy - DPIA relevance
- **eID processes identity data.** Using eID in a service means processing
  personal data; assess legal basis, minimisation and which attributes are
  actually transferred.
- **Qualified trust services** have strict security and traceability
  requirements. The provider must be registered and on the trust list.
- **Identity attributes:** transfer only the attributes the service needs
  (data minimisation, GDPR Art. 5(1)(c)). Avoid receiving national identity
  numbers when a sector-specific identifier suffices.
- **Logging of sign-ins** is often personal data. Define retention and access
  (GDPR Art. 32).
- **eIDAS and GDPR apply simultaneously.** eIDAS governs the identification and
  trust service; GDPR governs the personal data processed.

### Requirements for Norwegian public services
- Public bodies must offer eID sign-in at **high** level where necessary to
  protect personal data.
- **Digdir** manages ID-porten and shared solutions; check requirements for
  authentication level and attribute exchange.
- **The National Population Register:** issuers of electronic identity
  credentials may obtain data from it under § 1a of the Act.
""",
        article_refs=["Regulation (EU) No 910/2014 (eIDAS)",
                      "Regulation (EU) 2024/1183 (eIDAS 2)",
                      "Lov om elektroniske tillitstjenester (LOV-2018-06-15-44)",
                      "GDPR Art. 5(1)(c)", "GDPR Art. 32"]
    ),

    "nis2": GuidanceEntry(
        id="nis2",
        title="NIS2 - cybersecurity of network and information systems",
        category="eu_law",
        keywords=["nis2", "nis", "cybersikkerhet", "cybersecurity", "cyber",
                  "network and information systems", "digital sikkerhet",
                  "kritisk infrastruktur", "critical infrastructure",
                  "leverandorkjede", "supply chain", "sarbarheter", "vulnerabilities"],
        content_no="""
## NIS2 - nettverks- og informasjonssystemsikkerhet

**EU-direktiv:** Direktiv (EU) 2022/2555 (NIS2)
**EUR-Lex:** https://eur-lex.europa.eu/eli/dir/2022/2555/oj
**Norsk gjennomforing:** EOS-relevant; gjennomfores i norsk rett gjennom
**digitalsikkerhetsloven**. Folg regjeringen.no og NSM for oppdatert status og
hvilke sektorer/virksomheter som omfattes.

### Hva er NIS2?
NIS2 erstatter NIS1-direktivet og utvider omfanget betydelig:
- **Flere sektorer** - energi, transport, bank, helse, drikkevann, digital
  infrastruktur, IKT-tjenesteforvaltning, offentlig forvaltning, romfart.
- **To kategorier** - «essensielle» (essential) og «viktige» (important)
  virksomheter, med ulike tilsyns- og sanksjonsregimer.
- **Leverandorkjede** - virksomheter er ansvarlige for sikkerhet i sine
  leverandorer og tjenesteleverandorer.

### Krav til virksomheter
- **Risikostyring** av cybersikkerhet, godkjent av ledelsen.
- **Hendelsesvarsling** - tidlig varsel innen 24 timer, hendelsesvarsel innen
  72 timer, sluttrapport innen en maned.
- **Styring og ansvar** - ledelsen har personlig ansvar; kan holdes ansvarlig.
- **Forretningskontinuitet** - beredskap, krisehandtering, gjenoppretting.
- **Sikkerhet i leverandorkjeden** - kartlegging og krav til leverandorer.
- **Sarbarhetshandtering** - avdekke og handtere sarbarheter.

### Forholdet til GDPR
NIS2 og GDPR er komplementaere:
- **NIS2** = sikkerhet for nettverk og informasjonssystemer (tiltak, varsling,
  leverandorkjede).
- **GDPR** = behandling av personopplysninger (grunnlag, rettigheter, DPIA).
- **Personopplysningsbrudd utloser BEGGE regime:** meldeplikt til Datatilsynet
  (GDPR art. 33, innen 72 timer) OG sikkerhetsvarsling etter NIS2.
- **Sikkerhetsbrudd uten personopplysninger** kan likevel kreve NIS2-varsling.

### Relevans for DPIA
Prosjekter i NIS2-sektorer ma:
- vurdere om virksomheten er essensiell eller viktig,
- dokumentere risikostyring og ledelsesforankring,
- sikre leverandorkjede-kartlegging (kritiske tredjeparter),
- etablere varslingsrutiner som dekker bade NIS2 og GDPR art. 33,
- samordne DPIA kapittel 5 (tiltak) med NIS2-kravene.
""",
        content_en="""
## NIS2 - cybersecurity of network and information systems

**EU Directive:** Directive (EU) 2022/2555 (NIS2)
**EUR-Lex:** https://eur-lex.europa.eu/eli/dir/2022/2555/oj
**Norwegian implementation:** EEA-relevant; implemented through the Norwegian
**Digital Security Act** (digitalsikkerhetsloven). Monitor regjeringen.no and
NSM for current status and which sectors/undertakings are in scope.

### What is NIS2?
NIS2 replaces NIS1 and significantly widens the scope:
- **More sectors** - energy, transport, banking, health, drinking water,
  digital infrastructure, ICT service management, public administration, space.
- **Two categories** - "essential" and "important" entities, with different
  supervision and penalty regimes.
- **Supply chain** - entities are responsible for security in their suppliers
  and service providers.

### Requirements for entities
- **Cybersecurity risk management**, approved by management.
- **Incident reporting** - early warning within 24 hours, incident
  notification within 72 hours, final report within one month.
- **Governance and accountability** - management is personally accountable.
- **Business continuity** - contingency, crisis management, recovery.
- **Supply chain security** - mapping and requirements for suppliers.
- **Vulnerability handling** - detect and remediate vulnerabilities.

### Relationship to GDPR
NIS2 and GDPR are complementary:
- **NIS2** = security of network and information systems (measures, reporting,
  supply chain).
- **GDPR** = processing of personal data (basis, rights, DPIA).
- **A personal data breach triggers BOTH regimes:** notification to Datatilsynet
  (GDPR Art. 33, within 72 hours) AND a security notification under NIS2.
- **Security incidents without personal data** may still require NIS2 reporting.

### Relevance for DPIA
Projects in NIS2 sectors must:
- assess whether the entity is essential or important,
- document risk management and management accountability,
- ensure supply chain mapping (critical third parties),
- establish reporting routines covering both NIS2 and GDPR Art. 33,
- align DPIA chapter 5 (measures) with the NIS2 requirements.
""",
        article_refs=["Directive (EU) 2022/2555 (NIS2)", "digitalsikkerhetsloven",
                      "GDPR Art. 32", "GDPR Art. 33"]
    ),

    "dsa": GuidanceEntry(
        id="dsa",
        title="DSA - Digital Services Act",
        category="eu_law",
        keywords=["dsa", "digital services act", "plattform", "platform",
                  "intermediary", "formidlingstjeneste", "marked",
                  "recommender system", "anbefalingssystem", "dark patterns",
                  "advertising", "reklame", "transparency", "apnhet"],
        content_no="""
## DSA - Forordningen om digitale tjenester

**EU-forordning:** Forordning (EU) 2022/2065 (Digital Services Act)
**EUR-Lex:** https://eur-lex.europa.eu/eli/reg/2022/2065/oj
**Norsk gjennomforing:** EOS-relevant; gjennomfores i norsk rett. Folg
regjeringen.no for status og hvilket organ som blir nasjonal koordinator
(DSC - Digital Services Coordinator).

### Hva er DSA?
DSA regulerer formidlingstjenester og plattformer i EU/EOS:
- **Virkelighetsnoytralitet** vs. ansvar: fra «ren kanal» (mere conduit) til
  hosting og markedsplasser, med gradvis strengere plikter.
- **Sporbarhet og apenhet** - vilkar, prosedyrer og rapportering.
- **Ingen generell overvakingsplikt**, men plikt til a reagere pa ulovlig
  innhold nar man far kunnskap om det.

### Plikter etter storrelse
- **Alle formidlingstjenester:** vilkar, kontaktpunkt, apenhet.
- **Hosting:** varsel-og-handling, begrunnelse ved fjerning.
- **Plattformer:** klagehandtering, apenhet om anbefalingssystemer og reklame.
- **Store plattformer (VLOP):** systemrisikovurdering, uavhengig revisjon,
  kriseberedskap, datatilgang for forskere, forbud mot visse «dark patterns».

### Særlige forbud
- **Markedsforing basert pa profilering** ved bruk av særlige kategorier av
  data (GDPR art. 9) og data om barn er forbudt.
- **Dark patterns** som forvrenger eller svekker brukerens frie valg er forbudt.

### Forholdet til GDPR og personvern
- DSA og GDPR er komplementaere. DSA bygger ofte pa GDPR-begreper
  (personopplysninger, profilering, samtykke).
- **Reklame og anbefalingssystemer** behandler personopplysninger - krever
  GDPR-grunnlag og apenhet om hvordan systemet fungerer.
- **Forbudet mot profilering med særlige kategorier** gjelder uansett hva
  vilkarene sier.

### Relevans for DPIA
Plattformer og digitale tjenester ma:
- vurdere om tjenesten er formidlingstjeneste, hosting eller plattform,
- dokumentere apenhet om anbefalingssystemer og reklame,
- sikre at profilering folger bade GDPR og DSA-forbudet,
- vurdere systemrisiko (VLOP) og datatilgang for forskere,
- samordne med DPIA (profilering, formalsbegrensning, apenhet).
""",
        content_en="""
## DSA - Digital Services Act

**EU Regulation:** Regulation (EU) 2022/2065 (Digital Services Act)
**EUR-Lex:** https://eur-lex.europa.eu/eli/reg/2022/2065/oj
**Norwegian implementation:** EEA-relevant; implemented in Norwegian law. Monitor
regjeringen.no for status and the designated national coordinator
(DSC - Digital Services Coordinator).

### What is the DSA?
The DSA regulates intermediary services and platforms in the EU/EEA:
- **Neutrality vs. liability**: from "mere conduit" to hosting and
  marketplaces, with progressively stricter obligations.
- **Traceability and transparency** - terms, procedures and reporting.
- **No general monitoring obligation**, but a duty to act on illegal content
  once made aware of it.

### Obligations by size
- **All intermediary services:** terms, contact point, transparency.
- **Hosting:** notice-and-action, statement of reasons when removing.
- **Platforms:** complaint handling, transparency on recommender systems and ads.
- **Very large platforms (VLOPs):** systemic risk assessment, independent audit,
  crisis response, data access for researchers, ban on certain "dark patterns".

### Specific prohibitions
- **Advertising based on profiling** using special categories of data
  (GDPR Art. 9) and data of minors is prohibited.
- **Dark patterns** that distort or impair the user's free choice are prohibited.

### Relationship to GDPR and privacy
- The DSA and GDPR are complementary. The DSA often builds on GDPR concepts
  (personal data, profiling, consent).
- **Advertising and recommender systems** process personal data - require a
  GDPR basis and transparency about how the system works.
- **The ban on profiling with special categories** applies regardless of terms.

### Relevance for DPIA
Platforms and digital services must:
- assess whether the service is an intermediary, hosting or platform,
- document transparency on recommender systems and advertising,
- ensure profiling complies with both GDPR and the DSA ban,
- assess systemic risk (VLOP) and researcher data access,
- align with DPIA (profiling, purpose limitation, transparency).
""",
        article_refs=["Regulation (EU) 2022/2065 (DSA)", "GDPR Art. 9",
                      "GDPR Art. 22"]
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


# ── International standards for code review and privacy governance ─────────
#
# These entries let the code analyzer and DPIA flow map technical findings to
# recognised standards. They are guidance only — no standard is reproduced in
# full (NIST CSF 2.0, NIST Privacy Framework 1.0, HIPAA Security Rule,
# OWASP Top 10 Privacy Risks, ISO/IEC 27701 are all publicly available).
STANDARDS_GUIDANCE: dict[str, GuidanceEntry] = {
    "nist-privacy-framework": GuidanceEntry(
        id="nist-privacy-framework",
        title="NIST Privacy Framework 1.0",
        category="standards",
        keywords=["nist", "privacy framework", "identify", "govern", "control",
                  "communicate", "privacy risk", "nist pf"],
        content_no="""
## NIST Privacy Framework 1.0

**Kilde:** NIST Privacy Framework v1.0 (januar 2020)
**Nettside:** https://www.nist.gov/privacy-framework

### Fem kjernefunksjoner
- **Identify (ID)** — forsta dataforhold og personvernrisiko.
- **Govern (GV)** — etablere personvernstyring, roller og ansvar.
- **Control (CT)** — handtere data i samsvar med personvernprinsipper.
- **Communicate (CM)** — apenhet og rapportering til registrerte.
- **Protect (PR)** — sikkerhetstiltak (brukes sammen med CSF 2.0).

### Kartlegging til kode (code review)
- **CT.DM-P (Data Minimisation):** Koden samler bare inn det den trenger.
  Se etter innsamling av felter som ikke brukes, brede
  «SELECT *»-mønstre, ubrukte PII-felter.
- **CT.DM-P2 (Retention):** Definert og handhevet oppbevaringstid.
  Se etter manglende TTL, slettesrutiner, «soft delete» uten purge.
- **CT.DM-P3 (Quality/Accuracy):** Validere og rette data.
- **CM.P (Transparency):** Informere registrerte.
  Se etter personvernerklæring, meldinger ved innsamling.
- **PR.AC (Access Control):** Tilgangskontroll og minste privilegium.

### Relevans for DPIA
NIST PF er et risikostyringsrammeverk som komplementerer GDPR. Bruk det til a
strukturere tiltak i DPIA kapittel 5 (tiltak og kontroller) og til a vise
modenhet i personvernstyring.
""",
        content_en="""
## NIST Privacy Framework 1.0

**Source:** NIST Privacy Framework v1.0 (January 2020)
**Website:** https://www.nist.gov/privacy-framework

### Five core functions
- **Identify (ID)** — understand data relationships and privacy risk.
- **Govern (GV)** — establish privacy governance, roles and responsibilities.
- **Control (CT)** — manage data in line with privacy principles.
- **Communicate (CM)** — transparency and reporting to data subjects.
- **Protect (PR)** — security measures (used together with CSF 2.0).

### Mapping to code (code review)
- **CT.DM-P (Data Minimisation):** Code collects only what it needs.
  Look for collection of unused fields, broad "SELECT *" patterns, unused
  PII fields.
- **CT.DM-P2 (Retention):** Defined and enforced retention.
  Look for missing TTL, deletion routines, "soft delete" without purge.
- **CT.DM-P3 (Quality/Accuracy):** Validate and correct data.
- **CM.P (Transparency):** Inform data subjects.
  Look for privacy notice, collection-time messaging.
- **PR.AC (Access Control):** Access control and least privilege.

### Relevance for DPIA
The NIST PF is a risk-management framework that complements the GDPR. Use it to
structure the measures in DPIA chapter 5 (measures and controls) and to
demonstrate privacy governance maturity.
""",
        article_refs=["NIST Privacy Framework 1.0", "NIST CSF 2.0", "GDPR Art. 25"]
    ),

    "nist-csf": GuidanceEntry(
        id="nist-csf",
        title="NIST Cybersecurity Framework 2.0",
        category="standards",
        keywords=["nist", "csf", "cybersecurity framework", "govern",
                  "identify", "protect", "detect", "respond", "recover"],
        content_no="""
## NIST Cybersecurity Framework 2.0

**Kilde:** NIST CSF 2.0 (2024)
**Nettside:** https://www.nist.gov/cyberframework

### Seks funksjoner
- **Govern (GV)** — risikostyringsstrategi, roller, retningslinjer.
- **Identify (ID)** — eiendeler, risiko, forbedring.
- **Protect (PR)** — tilgangskontroll, opplaering, datasiakerhet.
- **Detect (DE)** — overvaking, avviksdeteksjon, hendelsesanalyse.
- **Respond (RS)** — hendelseshandtering, rapportering, kommunikasjon.
- **Recover (RC)** — gjenoppretting og forbedring.

### Kartlegging til kode (code review)
- **PR.AA (Identity & Access):** Se etter RBAC, MFA, tilgangsrevisjon.
- **PR.DS (Data Security):** Se etter kryptering i hvile og transit, hemmeligheter
  i miljoavariabler vs. hardkodet.
- **DE.CM (Continuous Monitoring):** Se etter logging, audit-spor, varsling.
- **ID.AM (Asset Management):** Se etter usikrede tjenester, apne porter,
  eksponerte endepunkter.
- **RS.MA (Incident Management):** Se etter feilhandtering som ikke lekker PII
  i logger/stack traces.

### Relevans for DPIA
GDPR art. 32 krever «et sikkerhetsniva som er egnet». NIST CSF 2.0 gir den
strukturen for a oppfylle det og dokumentere sikkerhetstiltak i DPIA.
""",
        content_en="""
## NIST Cybersecurity Framework 2.0

**Source:** NIST CSF 2.0 (2024)
**Website:** https://www.nist.gov/cyberframework

### Six functions
- **Govern (GV)** — risk management strategy, roles, policies.
- **Identify (ID)** — assets, risk, improvement.
- **Protect (PR)** — access control, training, data security.
- **Detect (DE)** — monitoring, anomaly detection, event analysis.
- **Respond (RS)** — incident management, reporting, communication.
- **Recover (RC)** — recovery and improvement.

### Mapping to code (code review)
- **PR.AA (Identity & Access):** Look for RBAC, MFA, access review.
- **PR.DS (Data Security):** Look for encryption at rest and in transit,
  secrets in environment variables vs. hard-coded.
- **DE.CM (Continuous Monitoring):** Look for logging, audit trails, alerting.
- **ID.AM (Asset Management):** Look for unsecured services, open ports,
  exposed endpoints.
- **RS.MA (Incident Management):** Look for error handling that does not leak
  PII into logs/stack traces.

### Relevance for DPIA
GDPR Art. 32 requires "a level of security appropriate to the risk". NIST CSF 2.0
provides the structure for meeting that and documenting security measures in a DPIA.
""",
        article_refs=["NIST CSF 2.0", "GDPR Art. 32"]
    ),

    "hipaa": GuidanceEntry(
        id="hipaa",
        title="HIPAA Security Rule (health data, US)",
        category="standards",
        keywords=["hipaa", "phi", "protected health information", "health",
                  "security rule", "technical safeguards", "us health"],
        content_no="""
## HIPAA Security Rule (US — helsedata)

**Kilde:** Health Insurance Portability and Accountability Act (HIPAA), 45 CFR
Part 160 og 164
**Merknad:** HIPAA gjelder for dekningspliktige enheter i USA. For norske
helsedata gjelder helsepersonelloven OG personopplysningsloven/GDPR i stedet.
HIPAA er tatt med fordi den brukes som referanse i internasjonale prosjekter.

### Hovedbegrep
- **PHI (Protected Health Information)** — helseopplysninger knyttet til en
  identifiserbar person.
- **Covered Entities** — helseleverandorer, helseplaner, clearinghouses.
- **Business Associates** — leverandorer som behandler PHI pa vegne av en
  dekningspliktig enhet (krever BAA — Business Associate Agreement).

### Sikkerhetsregelens tre typer tiltak
**1. Administrative Safeguards**
- Risikoanalyse og risikostyring
- Utpekt sikkerhetsansvarlig
- Opplaering av ansatte
- Hendelseshandteringsplan

**2. Physical Safeguards**
- Fysisk tilgangskontroll til systemer og utstyr
- Arbeidsstasjons- og enhetssikkerhet
- Kontroll med media (sikker sletting)

**3. Technical Safeguards**
- **Access Control (164.312(a))** — unike bruker-ID-er, nodtilgang,
  automatisk utlogging, kryptering.
- **Audit Controls (164.312(b))** — registrere og inspisere aktivitet i
  systemer som inneholder PHI.
- **Integrity (164.312(c))** — beskytte PHI mot uautorisert endring.
- **Person or Entity Authentication (164.312(d))** — verifisere identitet.
- **Transmission Security (164.312(e))** — kryptering ved overforing.

### Kartlegging til kode (code review)
- **Access Control:** Se etter unike bruker-ID-er, sesjonsutlop, ingen delte
  kontoer.
- **Audit Controls:** Se etter logging av tilgang til helsedata (hvem, hva, nar).
- **Encryption:** Se etter kryptering i hvile og transit for PHI.
- **Automatic Logoff:** Se etter inaktivitets-timeout.
- **Minimum Necessary:** Se etter at koden bare henter de PHI-feltene den trenger.

### Relevans for DPIA
Bruk HIPAA Technical Safeguards som sjekkliste for helsedata-prosjekter.
Norske prosjekter: bruk helsepersonelloven + GDPR, men HIPAA-mappene er nyttige
som teknisk sjekkliste.
""",
        content_en="""
## HIPAA Security Rule (US — health data)

**Source:** Health Insurance Portability and Accountability Act (HIPAA), 45 CFR
Parts 160 and 164
**Note:** HIPAA applies to covered entities in the US. For Norwegian health data,
the Health Personnel Act and the Personal Data Act/GDPR apply instead. HIPAA is
included because it is used as a reference in international projects.

### Key concepts
- **PHI (Protected Health Information)** — health information tied to an
  identifiable person.
- **Covered Entities** — health care providers, health plans, clearinghouses.
- **Business Associates** — vendors processing PHI on behalf of a covered
  entity (require a BAA — Business Associate Agreement).

### Three types of safeguards under the Security Rule
**1. Administrative Safeguards**
- Risk analysis and risk management
- Designated security official
- Workforce training
- Incident response plan

**2. Physical Safeguards**
- Physical access control to systems and equipment
- Workstation and device security
- Media controls (secure disposal)

**3. Technical Safeguards**
- **Access Control (164.312(a))** — unique user IDs, emergency access,
  automatic logoff, encryption.
- **Audit Controls (164.312(b))** — record and examine activity in systems
  containing PHI.
- **Integrity (164.312(c))** — protect PHI from unauthorised alteration.
- **Person or Entity Authentication (164.312(d))** — verify identity.
- **Transmission Security (164.312(e))** — encryption in transit.

### Mapping to code (code review)
- **Access Control:** Look for unique user IDs, session expiry, no shared accounts.
- **Audit Controls:** Look for logging of access to health data (who, what, when).
- **Encryption:** Look for encryption at rest and in transit for PHI.
- **Automatic Logoff:** Look for inactivity timeout.
- **Minimum Necessary:** Look for code that only retrieves the PHI fields it needs.

### Relevance for DPIA
Use HIPAA Technical Safeguards as a checklist for health data projects.
For Norwegian projects use the Health Personnel Act + GDPR, but the HIPAA
mappings are useful as a technical checklist.
""",
        article_refs=["HIPAA 45 CFR 164.312", "helsepersonelloven", "GDPR Art. 32"]
    ),

    "owasp-privacy": GuidanceEntry(
        id="owasp-privacy",
        title="OWASP Top 10 Privacy Risks",
        category="standards",
        keywords=["owasp", "privacy risks", "web privacy", "p1", "p2", "p3",
                  "excessive collection", "data leakage", "tracking"],
        content_no="""
## OWASP Top 10 Privacy Risks

**Kilde:** OWASP Top 10 Privacy Risks (owasp.org)
**Nettside:** https://owasp.org/www-project-top-10-privacy-risks/

### De ti risikoene
- **P1 — Web Application Vulnerabilities:** Sikkerhetshull som kan avslore
  personopplysninger (XSS, SQLi, IDOR).
- **P2 — Operator-sided Data Leakage:** Ansatte eller drift lekker data
  (logging, backups, support).
- **P3 — Insufficient Data Breach Response:** Manglende rutine for varsling
  og handtering.
- **P4 — Consent on Everything:** Samtykke brukt som universalgrunnlag uten
  reell kontroll.
- **P5 — Non-transparent Policies, Terms and Conditions:** Uforstaelige vilkar.
- **P6 — Insufficient Deletion of User Data:** Manglende sletting ved
  foresporsel eller utlop.
- **P7 — Insufficient Data Quality:** Feil i data far konsekvenser for den
  registrerte.
- **P8 — Missing or Insufficient Session Expiration:** Sesjoner utloper ikke.
- **P9 — Inability of Users to Access and Modify Data:** Manglende
  innsyns-/rettemulighet.
- **P10 — Collection of Data Not Required for User's Intended Purpose:**
  Overinnsamling av data.

### Kartlegging til kode (code review)
- **P1:** Se etter usikrede endepunkter, manglende autorisasjon, IDOR.
- **P6:** Se etter manglende DELETE ved foresporsel, «soft delete» uten purge.
- **P8:** Se etter sesjonskonfigurasjon (timeout, secure/httponly cookies).
- **P10:** Se etter innsamling av felter som ikke brukes.
- **P4:** Se etter samtykke-lage som brukes ubetinget.

### Relevans for DPIA
OWASP Privacy Risks er konkrete og tekniske — bruk dem til a fylle ut DPIA
kapittel 4 (risikovurdering) med gjenkjennbare, prioriterte risikoer.
""",
        content_en="""
## OWASP Top 10 Privacy Risks

**Source:** OWASP Top 10 Privacy Risks (owasp.org)
**Website:** https://owasp.org/www-project-top-10-privacy-risks/

### The ten risks
- **P1 — Web Application Vulnerabilities:** Security holes that can expose
  personal data (XSS, SQLi, IDOR).
- **P2 — Operator-sided Data Leakage:** Staff or operations leaking data
  (logging, backups, support).
- **P3 — Insufficient Data Breach Response:** Missing notification and handling
  procedure.
- **P4 — Consent on Everything:** Consent used as a universal basis without
  genuine control.
- **P5 — Non-transparent Policies, Terms and Conditions:** Incomprehensible terms.
- **P6 — Insufficient Deletion of User Data:** No deletion on request or expiry.
- **P7 — Insufficient Data Quality:** Errors in data harm the data subject.
- **P8 — Missing or Insufficient Session Expiration:** Sessions do not expire.
- **P9 — Inability of Users to Access and Modify Data:** No access/rectification.
- **P10 — Collection of Data Not Required for User's Intended Purpose:**
  Over-collection of data.

### Mapping to code (code review)
- **P1:** Look for unsecured endpoints, missing authorisation, IDOR.
- **P6:** Look for missing DELETE on request, "soft delete" without purge.
- **P8:** Look for session configuration (timeout, secure/httponly cookies).
- **P10:** Look for collection of unused fields.
- **P4:** Look for consent layers applied unconditionally.

### Relevance for DPIA
OWASP Privacy Risks are concrete and technical — use them to populate DPIA
chapter 4 (risk assessment) with recognisable, prioritised risks.
""",
        article_refs=["OWASP Top 10 Privacy Risks", "GDPR Art. 5", "GDPR Art. 17"]
    ),

    "iso-27701": GuidanceEntry(
        id="iso-27701",
        title="ISO/IEC 27701 (Privacy Information Management)",
        category="standards",
        keywords=["iso", "27701", "27701", "privacy information management",
                  "pims", "iso 27001", "certification", "audit"],
        content_no="""
## ISO/IEC 27701 — Personverninformasjonsstyring

**Kilde:** ISO/IEC 27701:2019 (Privacy Information Management System — PIMS)
**Relasjon:** Utvidelse av ISO/IEC 27001 (ISMS) og 27002.

### Hva er det?
- Et **styringssystem** for personvern som kan sertifiseres.
- Bygger pa ISO 27001 og legger til personvernspesifikke krav.
- Dekker bade **behandlingsansvarlige (PII Controllers)** og
  **databehandlere (PII Processors)**.
- Gir «audit-ready» dokumentasjon som kan brukes som bevis pa
  GDPR-art. 24-overholdelse (ansvarlighetsprinsippet).

### Hovedomrader for behandlingsansvarlige
- **Art. 7.2 — Conditions for collection and processing:** Grunnlag,
  formal, dataminimering, samtykke.
- **Art. 7.3 — Obligations to PII principals:** Informasjon, innsyn, retting,
  sletting.
- **Art. 7.4 — Privacy by design and by default:** Innebygd personvern.
- **Art. 7.5 — PII sharing, transfer and disclosure:** Deling og overforing.

### Hovedomrader for databehandlere
- **Art. 8.2 — Conditions for collection and processing**
- **Art. 8.3 — Obligations to PII principals**
- **Art. 8.4 — Privacy by design and by default**
- **Art. 8.5 — PII sharing, transfer and disclosure**

### Kartlegging til kode (code review)
ISO 27701 gir ikke kodekontroller direkte, men peker pa 27002-kontroller.
Relevante for kode:
- **8.10 Informasjonssletting** — se etter slettesrutiner.
- **8.11 Maskering av data** — se etter pseudonymisering/maskering.
- **8.12 Forebygging av datalekkasje** — DLP, utdatafiltrering.
- **8.24 Bruk av kryptografi** — se etter kryptering og nokkelhandtering.
- **8.16 Overvaking** — logging og avviksdeteksjon.

### Relevans for DPIA
ISO/IEC 27701 gjor DPIA-arbeidet revisjonsklart. Mapp tiltak i DPIA kapittel 5
til 27701-kontroller for a vise modenhet og lette sertifisering.
""",
        content_en="""
## ISO/IEC 27701 — Privacy Information Management

**Source:** ISO/IEC 27701:2019 (Privacy Information Management System — PIMS)
**Relationship:** Extension of ISO/IEC 27001 (ISMS) and 27002.

### What is it?
- A certifiable **management system** for privacy.
- Builds on ISO 27001 and adds privacy-specific requirements.
- Covers both **PII Controllers** and **PII Processors**.
- Provides "audit-ready" documentation that can evidence
  GDPR Art. 24 compliance (accountability principle).

### Main areas for controllers
- **Art. 7.2 — Conditions for collection and processing:** Basis,
  purpose, data minimisation, consent.
- **Art. 7.3 — Obligations to PII principals:** Information, access,
  rectification, erasure.
- **Art. 7.4 — Privacy by design and by default:** Data protection by design.
- **Art. 7.5 — PII sharing, transfer and disclosure:** Sharing and transfers.

### Main areas for processors
- **Art. 8.2 — Conditions for collection and processing**
- **Art. 8.3 — Obligations to PII principals**
- **Art. 8.4 — Privacy by design and by default**
- **Art. 8.5 — PII sharing, transfer and disclosure**

### Mapping to code (code review)
ISO 27701 does not give code controls directly, but points to 27002 controls.
Relevant for code:
- **8.10 Information deletion** — look for deletion routines.
- **8.11 Data masking** — look for pseudonymisation/masking.
- **8.12 Data leakage prevention** — DLP, output filtering.
- **8.24 Use of cryptography** — look for encryption and key management.
- **8.16 Monitoring** — logging and anomaly detection.

### Relevance for DPIA
ISO/IEC 27701 makes DPIA work audit-ready. Map measures in DPIA chapter 5 to
27701 controls to demonstrate maturity and ease certification.
""",
        article_refs=["ISO/IEC 27701:2019", "ISO/IEC 27002:2022", "GDPR Art. 24"]
    ),
}


def search_knowledge_base(
    query: str,
    language: str = "en",
    max_results: int = 5
) -> list[dict[str, str]]:
    """
    Search the GDPR knowledge base using pre-indexed keyword matching.

    Args:
        query: Search query string
        language: 'no' for Norwegian, 'en' for English
        max_results: Maximum number of results to return

    Returns:
        List of matching guidance entries
    """
    query_lower = query.lower()
    query_words = set(query_lower.split())

    # Exact ID match (e.g. 'art-35', 'personopplysningsloven')
    # This ensures that looking up a specific law ID always returns it
    for entry in _ALL_ENTRIES:
        if entry.id == query_lower:
            return [{
                "id": entry.id,
                "title": entry.title,
                "category": entry.category,
                "content": (entry.content_no if language == "no" else entry.content_en).strip(),
                "references": ", ".join(entry.article_refs),
                "relevance_score": 100
            }]

    results: list[tuple[int, GuidanceEntry]] = []

    for entry in _ALL_ENTRIES:
        score = 0

        # Check title match
        if query_lower in entry.title.lower():
            score += 10

        # Check pre-indexed keyword matches
        for keyword in _KEYWORD_INDEX.get(entry.id, []):
            if keyword in query_lower:
                score += 5
            elif any(word in keyword for word in query_words):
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

    output: list[dict[str, Any]] = []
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

    # Norwegian Legal Sources
    sections.append("\n# Norwegian Legal Sources\n")
    for entry in NORWEGIAN_LEGAL_SOURCES.values():
        content = entry.content_no if language == "no" else entry.content_en
        sections.append(content.strip())

    # Datatilsynet Guidance
    sections.append("\n# Datatilsynet Guidance\n")
    for entry in DATATILSYNET_GUIDANCE.values():
        content = entry.content_no if language == "no" else entry.content_en
        sections.append(content.strip())

    # International standards
    sections.append("\n# International Standards\n")
    for entry in STANDARDS_GUIDANCE.values():
        content = entry.content_no if language == "no" else entry.content_en
        sections.append(content.strip())

    return "\n\n".join(sections)


# Pre-index all entries and keywords at module load time for fast search
_ALL_ENTRIES: list[GuidanceEntry] = []
_KEYWORD_INDEX: dict[str, set[str]] = {}


def _build_search_index() -> None:
    """Build the pre-computed search index from all guidance sources."""
    global _ALL_ENTRIES, _KEYWORD_INDEX

    _ALL_ENTRIES = (
        list(GDPR_ARTICLES.values())
        + list(NORWEGIAN_LEGAL_SOURCES.values())
        + list(DATATILSYNET_GUIDANCE.values())
        + list(STANDARDS_GUIDANCE.values())
    )

    for entry in _ALL_ENTRIES:
        _KEYWORD_INDEX[entry.id] = {keyword.lower() for keyword in entry.keywords}


_build_search_index()
