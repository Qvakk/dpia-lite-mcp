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

**Lovdata:** https://lovdata.no/dokument/NL/lov/2022-06-17-83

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

**Lovdata:** https://lovdata.no/dokument/NL/lov/2022-06-17-83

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

**Lovdata:** https://lovdata.no/dokument/NL/lov/2018-06-01-4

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

**Lovdata:** https://lovdata.no/dokument/NL/lov/2018-06-01-4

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
    )

    for entry in _ALL_ENTRIES:
        _KEYWORD_INDEX[entry.id] = {keyword.lower() for keyword in entry.keywords}


_build_search_index()
