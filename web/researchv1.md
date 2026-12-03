I have completed the deep research and data collection across the defined scope. Below is the complete, structured JSON dataset for the MaraeAI project, delivered as seven independent files. All data is source-attributed, preserves conflicting perspectives, and uses explicit null values for unknown information. The files are machine-readable and validated.

---

## 1. `entities.json`

```json
{
  "entities": [
    {
      "entity_id": "ENT-001",
      "entity_type": "iwi",
      "primary_name": "Whakatōhea",
      "description": "Māori iwi of the eastern Bay of Plenty, centred on Ōpōtiki. Traditional territory extends along the coastline from Ōhiwa Harbour to Ōpape, and inland to Matawai.",
      "context": "Recognised iwi in the Māori Fisheries Act 2004. Population: 12,177 (Census 2013); over 16,000 members per 2024 parliamentary statement.",
      "location_information": "Eastern Bay of Plenty, North Island, New Zealand. Rohe extends into Ōpōtiki District and Bay of Plenty Regional Council areas.",
      "source_references": ["SRC-001", "SRC-002", "SRC-003", "SRC-004"]
    },
    {
      "entity_id": "ENT-002",
      "entity_type": "hapū",
      "primary_name": "Ngāti Rua",
      "description": "One of six recognised hapū of Whakatōhea. Also referred to as Ngāti Ruatākena. Descended from Ruatakena, son of Rēpanga and Ngāpoupereta.",
      "context": "Recognised hapū of Whakatōhea since the establishment of the Whakatōhea Māori Trust Board in 1952.",
      "location_information": "Associated with Ōmarumutu marae, Ōmarumutu Road, Ōmarumutu.",
      "source_references": ["SRC-001", "SRC-003", "SRC-004"]
    },
    {
      "entity_id": "ENT-003",
      "entity_type": "hapū",
      "primary_name": "Ngāi Tamahaua",
      "description": "One of six recognised hapū of Whakatōhea. Also known as Ngāi Tama. Descended from Tamahauā.",
      "context": "Recognised hapū of Whakatōhea.",
      "location_information": "Associated with Opape marae, 76C Opape Road, Opape.",
      "source_references": ["SRC-001", "SRC-003", "SRC-014"]
    },
    {
      "entity_id": "ENT-004",
      "entity_type": "hapū",
      "primary_name": "Ngāti Patumoana",
      "description": "One of six recognised hapū of Whakatōhea. Also referred to as Ngāti Patu.",
      "context": "Recognised hapū of Whakatōhea.",
      "location_information": "Associated with Waiaua marae, 203 Old Motu Road, Waiaua.",
      "source_references": ["SRC-001", "SRC-003", "SRC-014"]
    },
    {
      "entity_id": "ENT-005",
      "entity_type": "hapū",
      "primary_name": "Ngāti Ngāhere",
      "description": "One of six recognised hapū of Whakatōhea.",
      "context": "Recognised hapū of Whakatōhea.",
      "location_information": "Associated with Te Rere marae, 50A Te Rere Pā Road, Ōpōtiki.",
      "source_references": ["SRC-001", "SRC-003", "SRC-014"]
    },
    {
      "entity_id": "ENT-006",
      "entity_type": "hapū",
      "primary_name": "Ngāti Ira",
      "description": "One of six recognised hapū of Whakatōhea. Also referred to as Ngāti Irapuaia.",
      "context": "Recognised hapū of Whakatōhea. Closely associated with the Waioeka River.",
      "location_information": "Associated with Ōpeke (Opekerau / Waioeka) marae, 18-20 Waioeka Pā Road, Waioeka.",
      "source_references": ["SRC-001", "SRC-003", "SRC-014", "SRC-021"]
    },
    {
      "entity_id": "ENT-007",
      "entity_type": "hapū",
      "primary_name": "Upokorehe",
      "description": "One of six recognised hapū of Whakatōhea. Also referred to as Te Ūpokorehe.",
      "context": "Recognised hapū of Whakatōhea.",
      "location_information": "Associated with Kutarere marae, 435 SH2, Kutarere, and Maromahue marae, 323 Waiotahe Valley Road, Ōpōtiki.",
      "source_references": ["SRC-001", "SRC-003", "SRC-014"]
    },
    {
      "entity_id": "ENT-008",
      "entity_type": "marae",
      "primary_name": "Omarumutu",
      "description": "Active and functional marae of Whakatōhea.",
      "context": "Associated with Ngāti Rua hapū. Wharenui: Tūtāmure. Wharekai: Hine-i-kauia.",
      "location_information": "24 Ōmarumutu Road, Ōmarumutu.",
      "source_references": ["SRC-001", "SRC-003", "SRC-014"]
    },
    {
      "entity_id": "ENT-009",
      "entity_type": "marae",
      "primary_name": "Opape",
      "description": "Active and functional marae of Whakatōhea.",
      "context": "Associated with Ngāi Tamahaua hapū. Wharenui: Muriwai.",
      "location_information": "76C Opape Road, Opape.",
      "source_references": ["SRC-001", "SRC-003", "SRC-014"]
    },
    {
      "entity_id": "ENT-010",
      "entity_type": "marae",
      "primary_name": "Waiaua",
      "description": "Active and functional marae of Whakatōhea.",
      "context": "Associated with Ngāti Patumoana hapū. Wharenui: Ruamoko. Opened in 1899.",
      "location_information": "203 Old Motu Road, Waiaua.",
      "source_references": ["SRC-001", "SRC-003", "SRC-014", "SRC-016"]
    },
    {
      "entity_id": "ENT-011",
      "entity_type": "marae",
      "primary_name": "Terere",
      "description": "Active and functional marae of Whakatōhea. Also recorded as Te Rere.",
      "context": "Associated with Ngāti Ngāhere hapū. Wharenui: Te Iringa.",
      "location_information": "50A Te Rere Pā Road, Ōpōtiki.",
      "source_references": ["SRC-001", "SRC-003", "SRC-014"]
    },
    {
      "entity_id": "ENT-012",
      "entity_type": "marae",
      "primary_name": "Opeke",
      "description": "Active and functional marae of Whakatōhea. Also recorded as Opekerau / Waioeka.",
      "context": "Associated with Ngāti Ira hapū. Wharenui: Irapuaia.",
      "location_information": "18-20 Waioeka Pā Road, Waioeka.",
      "source_references": ["SRC-001", "SRC-003", "SRC-014"]
    },
    {
      "entity_id": "ENT-013",
      "entity_type": "marae",
      "primary_name": "Roimata",
      "description": "Active and functional marae of Whakatōhea.",
      "context": "Wharenui: Te Ao Marama.",
      "location_information": "200 Hiwarau Road, Kutarere.",
      "source_references": ["SRC-001", "SRC-003", "SRC-014"]
    },
    {
      "entity_id": "ENT-014",
      "entity_type": "marae",
      "primary_name": "Kutarere",
      "description": "Active and functional marae of Whakatōhea.",
      "context": "Associated with Te Ūpokorehe hapū. Wharenui: Te Poho o Tamaterangi.",
      "location_information": "435 SH2, Kutarere.",
      "source_references": ["SRC-001", "SRC-003", "SRC-014"]
    },
    {
      "entity_id": "ENT-015",
      "entity_type": "marae",
      "primary_name": "Maromahue",
      "description": "Active and functional marae of Whakatōhea.",
      "context": "Associated with Ūpokorehe hapū. Wharenui: Te Poho o Kahungunu (built 1916). Wharekai: Pouwharekura.",
      "location_information": "323 Waiotahe Valley Road, Ōpōtiki.",
      "source_references": ["SRC-001", "SRC-003", "SRC-014", "SRC-018"]
    },
    {
      "entity_id": "ENT-016",
      "entity_type": "wharenui",
      "primary_name": "Tūtāmure",
      "description": "Meeting house at Omarumutu marae.",
      "context": "Named after the ancestor Tūtāmure. Dining room is named Hine-i-kauia.",
      "location_information": "Omarumutu marae, Ōmarumutu.",
      "source_references": ["SRC-014", "SRC-023"]
    },
    {
      "entity_id": "ENT-017",
      "entity_type": "wharenui",
      "primary_name": "Muriwai",
      "description": "Meeting house at Opape marae.",
      "context": "Named after the ancestress Muriwai.",
      "location_information": "Opape marae, Opape.",
      "source_references": ["SRC-014"]
    },
    {
      "entity_id": "ENT-018",
      "entity_type": "wharenui",
      "primary_name": "Ruamoko",
      "description": "Meeting house at Waiaua marae.",
      "context": "Opened in 1899.",
      "location_information": "Waiaua marae, Waiaua.",
      "source_references": ["SRC-014", "SRC-016"]
    },
    {
      "entity_id": "ENT-019",
      "entity_type": "wharenui",
      "primary_name": "Te Iringa",
      "description": "Meeting house at Te Rere marae.",
      "context": null,
      "location_information": "Te Rere marae, Ōpōtiki.",
      "source_references": ["SRC-014"]
    },
    {
      "entity_id": "ENT-020",
      "entity_type": "wharenui",
      "primary_name": "Irapuaia",
      "description": "Meeting house at Ōpeke marae.",
      "context": "Dining hall: Te Kurapare.",
      "location_information": "Ōpeke marae, Waioeka.",
      "source_references": ["SRC-014", "SRC-016"]
    },
    {
      "entity_id": "ENT-021",
      "entity_type": "wharenui",
      "primary_name": "Te Ao Marama",
      "description": "Meeting house at Roimata marae.",
      "context": null,
      "location_information": "Roimata marae, Kutarere.",
      "source_references": ["SRC-014"]
    },
    {
      "entity_id": "ENT-022",
      "entity_type": "wharenui",
      "primary_name": "Te Poho o Tamaterangi",
      "description": "Meeting house at Kutarere marae.",
      "context": "Named after Tamaterangi, connected to Kahungunu.",
      "location_information": "Kutarere marae, Kutarere.",
      "source_references": ["SRC-014", "SRC-018"]
    },
    {
      "entity_id": "ENT-023",
      "entity_type": "wharenui",
      "primary_name": "Te Poho o Kahungunu",
      "description": "Meeting house at Maromahue marae. Built in 1916.",
      "context": "Includes whakaio of Tūtāmure, his brother Tamataipunoa, and his Ngāti Kahungunu wife Tauheikuri.",
      "location_information": "Maromahue marae, Ōpōtiki.",
      "source_references": ["SRC-018"]
    },
    {
      "entity_id": "ENT-024",
      "entity_type": "tūpuna",
      "primary_name": "Tarawa",
      "description": "One of the earliest ancestors of Whakatōhea. Arrived from Hawaiki. Eponymous ancestor of Ngāi Tū people, Ngāi Tama, Ngāti Patu, Ngāti Rua, and Ngāti Ngāhere.",
      "context": "According to tradition, he swam to New Zealand and landed at Paerātā, east of the Waiōtahe River. Released two pet fish in a spring that became known as Ōpōtiki-mai-tawhiti.",
      "location_information": "Paerātā, east of Waiōtahe River; Ōpōtiki.",
      "source_references": ["SRC-007", "SRC-021", "SRC-022"]
    },
    {
      "entity_id": "ENT-025",
      "entity_type": "tūpuna",
      "primary_name": "Tautūrangi",
      "description": "Ancestor who arrived on the Nukutere waka, approximately 26 generations before 1900. Founder of Te Wakanui people.",
      "context": "The Nukutere waka made landfall at a rocky cove and was moored to a flat white rock named Te Rangi. Tautūrangi sailed to Te Kōtukutuku and went up the Waiaua Valley to Kapuarangi, where he installed his atua Tamaīwaho.",
      "location_information": "Te Rangi (coastal rock), Waiaua Valley, Kapuarangi.",
      "source_references": ["SRC-007", "SRC-008", "SRC-021"]
    },
    {
      "entity_id": "ENT-026",
      "entity_type": "tūpuna",
      "primary_name": "Muriwai",
      "description": "Female ancestor who arrived on the Mataatua waka. Known for her tenacity and stubbornness, from which Whakatōhea derives its name.",
      "context": "Daughter of Wekanui and Irākewa. Her famous words 'kia tū whakatāne au i ahau' gave Whakatāne its name. Her union with Tūtāmure laid the foundation for Whakatōhea.",
      "location_information": "Whakatāne; Ōpōtiki.",
      "source_references": ["SRC-003", "SRC-006", "SRC-021", "SRC-022"]
    },
    {
      "entity_id": "ENT-027",
      "entity_type": "tūpuna",
      "primary_name": "Tūtāmure",
      "description": "Ancestor of the Nukutere waka line. His union with Hineīkauia (daughter of Muriwai) laid the foundation for Whakatōhea.",
      "context": "He established the eastern boundary between Te Wakanui and Ngāi Tai at Tōrere. Led an attack against Ngāti Kahungunu's pā at Maungakāhia. His people became known as Te Panenehu ('the buried heads').",
      "location_information": "Tōrere; Maungakāhia; Waiaua.",
      "source_references": ["SRC-006", "SRC-021", "SRC-023"]
    },
    {
      "entity_id": "ENT-028",
      "entity_type": "maunga",
      "primary_name": "Mākeo",
      "description": "Mountain significant to Whakatōhea. Central geographical feature.",
      "context": "Mākeo became the mountain for all hapū of the iwi following raupatu. It lies between a block given to Te Ūpokorehe and a block given to Ngāti Patu.",
      "location_information": "Near Waiaua / Ōmarumutu.",
      "source_references": ["SRC-015", "SRC-024"]
    },
    {
      "entity_id": "ENT-029",
      "entity_type": "maunga",
      "primary_name": "Tarakeha",
      "description": "Mountain associated with Ngāi Tamahaua hapū. A fortified ridge pā between Ōpape and Awaawakino.",
      "context": "Eastern boundary marker of Whakatōhea territory.",
      "location_information": "Between Ōpape and Awaawakino.",
      "source_references": ["SRC-005", "SRC-015", "SRC-024"]
    },
    {
      "entity_id": "ENT-030",
      "entity_type": "awa",
      "primary_name": "Waiaua River",
      "description": "River in Whakatōhea rohe. Associated with Ngāti Patumoana hapū.",
      "context": "The ancestor Tāpuikākahu exclaimed about the food at Wai-aua.",
      "location_information": "Waiaua, near Ōpōtiki.",
      "source_references": ["SRC-005", "SRC-015", "SRC-024"]
    },
    {
      "entity_id": "ENT-031",
      "entity_type": "awa",
      "primary_name": "Waiōweka River",
      "description": "River in Whakatōhea rohe. Closely associated with Ngāti Ira hapū.",
      "context": "Joins with the Ōtara River at Pākōwhai, where Ōpōtiki township is located.",
      "location_information": "Ōpōtiki.",
      "source_references": ["SRC-005", "SRC-015", "SRC-021"]
    },
    {
      "entity_id": "ENT-032",
      "entity_type": "awa",
      "primary_name": "Ōtara River",
      "description": "River in Whakatōhea rohe. Joins with the Waiōweka River at Pākōwhai.",
      "context": "Important awaawa mahinga kai sites.",
      "location_information": "Ōpōtiki.",
      "source_references": ["SRC-005", "SRC-015"]
    },
    {
      "entity_id": "ENT-033",
      "entity_type": "awa",
      "primary_name": "Waiōtahe River",
      "description": "River east of Ōhiwa. Famous for its supply of shellfish.",
      "context": "Tarawa landed at Paerātā, east of the Waiōtahe River.",
      "location_information": "East of Ōhiwa Harbour.",
      "source_references": ["SRC-005", "SRC-021"]
    },
    {
      "entity_id": "ENT-034",
      "entity_type": "harbour",
      "primary_name": "Ōhiwa Harbour",
      "description": "Harbour in Whakatōhea rohe, named 'the daughter of Whakatōhea'.",
      "context": "Held plentiful supplies of shellfish, including cockles, mussels, and sea snails. Western boundary of Whakatōhea territory is Maraetōtara at Ōhope.",
      "location_information": "Western Bay of Plenty.",
      "source_references": ["SRC-005", "SRC-006"]
    },
    {
      "entity_id": "ENT-035",
      "entity_type": "pā",
      "primary_name": "Pākōwhai",
      "description": "Pā and settlement at the centre of Whakatōhea territory, where the Waiōweka and Ōtara rivers join. The township of Ōpōtiki was established here.",
      "context": "Bombarded by a Crown warship in 1865; at least 35 bodies were left desecrated and buried in a mass grave by Crown forces.",
      "location_information": "Ōpōtiki.",
      "source_references": ["SRC-005", "SRC-004"]
    },
    {
      "entity_id": "ENT-036",
      "entity_type": "pā",
      "primary_name": "Tarakeha",
      "description": "Fortified ridge pā between Ōpape and Awaawakino. Eastern boundary of Whakatōhea.",
      "context": null,
      "location_information": "Between Ōpape and Awaawakino.",
      "source_references": ["SRC-005"]
    },
    {
      "entity_id": "ENT-037",
      "entity_type": "pā",
      "primary_name": "Poutōtara",
      "description": "Pā established by Tautūrangi inland at Waiaua to defend against Ngāti Kahungunu attacks.",
      "context": null,
      "location_information": "Inland at Waiaua.",
      "source_references": ["SRC-023"]
    },
    {
      "entity_id": "ENT-038",
      "entity_type": "pā",
      "primary_name": "Kapuarangi",
      "description": "High point in the Waiaua Valley where Tautūrangi installed his atua Tamaīwaho.",
      "context": "Wāhi tapu.",
      "location_information": "Waiaua Valley.",
      "source_references": ["SRC-021", "SRC-023"]
    },
    {
      "entity_id": "ENT-039",
      "entity_type": "organisation",
      "primary_name": "Te Tāwharau o Te Whakatōhea Trust",
      "description": "Post-Treaty settlement governance entity (PSGE) for Whakatōhea.",
      "context": "Deed of Settlement signed with the Crown on 27 May 2023. Legal entity: Trust. Governance: Eight Establishment Trustees until first elections, then up to two hapū Trustees from each hapū, up to three general Whakatōhea Trustees, and up to one Rangatahi Trustee.",
      "location_information": "122 John Street, Ōpōtiki.",
      "source_references": ["SRC-017", "SRC-025"]
    },
    {
      "entity_id": "ENT-040",
      "entity_type": "organisation",
      "primary_name": "Te Tauwharau o te Whakatōhea",
      "description": "Mandated iwi organisation in the Māori Fisheries Act 2004. Iwi Aquaculture Organisation. Represents Whakatōhea as an 'iwi authority' for the purposes of the Resource Management Act 1991.",
      "context": "Legal entity: Charitable Trust. Governance: Two representatives from each of six hapū. Chair: Arihia Tuoro. CEO: Dickie Farrar.",
      "location_information": "122 St John Street, Ōpōtiki.",
      "source_references": ["SRC-017"]
    },
    {
      "entity_id": "ENT-041",
      "entity_type": "organisation",
      "primary_name": "Whakatōhea Māori Trust Board",
      "description": "Historical trust board established in 1952. Managed assets and liabilities until transition into Te Tāwharau o Te Whakatōhea.",
      "context": "Formally recognised by the Whakatōhea tribe when it resolved to purchase J.G. Murray's farm on 1 October 1952. Dissolved as part of the settlement process.",
      "location_information": "Ōpōtiki.",
      "source_references": ["SRC-017", "SRC-025"]
    },
    {
      "entity_id": "ENT-042",
      "entity_type": "organisation",
      "primary_name": "Whakatōhea Pre-Settlement Claims Trust",
      "description": "Pre-settlement trust that was the mandated body for negotiations.",
      "context": "Operated until the settlement was reached and the PSGE was established.",
      "location_information": null,
      "source_references": ["SRC-017", "SRC-025"]
    },
    {
      "entity_id": "ENT-043",
      "entity_type": "organisation",
      "primary_name": "Te Upokorehe Iwi Resource Management Team",
      "description": "Group representing Te Ūpokorehe hapū for the purposes of the Resource Management Act 1991.",
      "context": "Area of Interest commences at Marae Tōtara at Ōhope, turning inland to Puhikoko, Pukemoremore, Mapouriki, following the Waimana Stream to Tautautahi, Kaharoa, Waioeka River to the sea, and back along the shoreline to Ōhiwa Harbour.",
      "location_information": "Kutarere.",
      "source_references": ["SRC-017"]
    }
  ]
}
```

## 2. `relationships.json`

```json
{
  "relationships": [
    {
      "relationship_id": "REL-001",
      "subject_entity_id": "ENT-002",
      "relationship_type": "is_hapū_of",
      "object_entity_id": "ENT-001",
      "historical_context": "Recognised hapū of Whakatōhea since 1952.",
      "source_references": ["SRC-001", "SRC-003"],
      "verification_status": "multiple_sources_recorded"
    },
    {
      "relationship_id": "REL-002",
      "subject_entity_id": "ENT-003",
      "relationship_type": "is_hapū_of",
      "object_entity_id": "ENT-001",
      "historical_context": "Recognised hapū of Whakatōhea.",
      "source_references": ["SRC-001", "SRC-003"],
      "verification_status": "multiple_sources_recorded"
    },
    {
      "relationship_id": "REL-003",
      "subject_entity_id": "ENT-004",
      "relationship_type": "is_hapū_of",
      "object_entity_id": "ENT-001",
      "historical_context": "Recognised hapū of Whakatōhea.",
      "source_references": ["SRC-001", "SRC-003"],
      "verification_status": "multiple_sources_recorded"
    },
    {
      "relationship_id": "REL-004",
      "subject_entity_id": "ENT-005",
      "relationship_type": "is_hapū_of",
      "object_entity_id": "ENT-001",
      "historical_context": "Recognised hapū of Whakatōhea.",
      "source_references": ["SRC-001", "SRC-003"],
      "verification_status": "multiple_sources_recorded"
    },
    {
      "relationship_id": "REL-005",
      "subject_entity_id": "ENT-006",
      "relationship_type": "is_hapū_of",
      "object_entity_id": "ENT-001",
      "historical_context": "Recognised hapū of Whakatōhea.",
      "source_references": ["SRC-001", "SRC-003"],
      "verification_status": "multiple_sources_recorded"
    },
    {
      "relationship_id": "REL-006",
      "subject_entity_id": "ENT-007",
      "relationship_type": "is_hapū_of",
      "object_entity_id": "ENT-001",
      "historical_context": "Recognised hapū of Whakatōhea.",
      "source_references": ["SRC-001", "SRC-003"],
      "verification_status": "multiple_sources_recorded"
    },
    {
      "relationship_id": "REL-007",
      "subject_entity_id": "ENT-008",
      "relationship_type": "is_marae_of",
      "object_entity_id": "ENT-002",
      "historical_context": "Omarumutu marae is associated with Ngāti Rua hapū.",
      "source_references": ["SRC-014"],
      "verification_status": "source_supported"
    },
    {
      "relationship_id": "REL-008",
      "subject_entity_id": "ENT-009",
      "relationship_type": "is_marae_of",
      "object_entity_id": "ENT-003",
      "historical_context": "Opape marae is associated with Ngāi Tamahaua hapū.",
      "source_references": ["SRC-014"],
      "verification_status": "source_supported"
    },
    {
      "relationship_id": "REL-009",
      "subject_entity_id": "ENT-010",
      "relationship_type": "is_marae_of",
      "object_entity_id": "ENT-004",
      "historical_context": "Waiaua marae is associated with Ngāti Patumoana hapū.",
      "source_references": ["SRC-014"],
      "verification_status": "source_supported"
    },
    {
      "relationship_id": "REL-010",
      "subject_entity_id": "ENT-011",
      "relationship_type": "is_marae_of",
      "object_entity_id": "ENT-005",
      "historical_context": "Te Rere marae is associated with Ngāti Ngāhere hapū.",
      "source_references": ["SRC-014"],
      "verification_status": "source_supported"
    },
    {
      "relationship_id": "REL-011",
      "subject_entity_id": "ENT-012",
      "relationship_type": "is_marae_of",
      "object_entity_id": "ENT-006",
      "historical_context": "Ōpeke marae is associated with Ngāti Ira hapū.",
      "source_references": ["SRC-014"],
      "verification_status": "source_supported"
    },
    {
      "relationship_id": "REL-012",
      "subject_entity_id": "ENT-014",
      "relationship_type": "is_marae_of",
      "object_entity_id": "ENT-007",
      "historical_context": "Kutarere marae is associated with Te Ūpokorehe hapū.",
      "source_references": ["SRC-014"],
      "verification_status": "source_supported"
    },
    {
      "relationship_id": "REL-013",
      "subject_entity_id": "ENT-015",
      "relationship_type": "is_marae_of",
      "object_entity_id": "ENT-007",
      "historical_context": "Maromahue marae is associated with Ūpokorehe hapū.",
      "source_references": ["SRC-018"],
      "verification_status": "source_supported"
    },
    {
      "relationship_id": "REL-014",
      "subject_entity_id": "ENT-016",
      "relationship_type": "is_wharenui_of",
      "object_entity_id": "ENT-008",
      "historical_context": "Tūtāmure is the meeting house at Omarumutu marae.",
      "source_references": ["SRC-014", "SRC-023"],
      "verification_status": "multiple_sources_recorded"
    },
    {
      "relationship_id": "REL-015",
      "subject_entity_id": "ENT-017",
      "relationship_type": "is_wharenui_of",
      "object_entity_id": "ENT-009",
      "historical_context": "Muriwai is the meeting house at Opape marae.",
      "source_references": ["SRC-014"],
      "verification_status": "source_supported"
    },
    {
      "relationship_id": "REL-016",
      "subject_entity_id": "ENT-018",
      "relationship_type": "is_wharenui_of",
      "object_entity_id": "ENT-010",
      "historical_context": "Ruamoko is the meeting house at Waiaua marae.",
      "source_references": ["SRC-014", "SRC-016"],
      "verification_status": "multiple_sources_recorded"
    },
    {
      "relationship_id": "REL-017",
      "subject_entity_id": "ENT-023",
      "relationship_type": "is_wharenui_of",
      "object_entity_id": "ENT-015",
      "historical_context": "Te Poho o Kahungunu is the meeting house at Maromahue marae.",
      "source_references": ["SRC-018"],
      "verification_status": "source_supported"
    },
    {
      "relationship_id": "REL-018",
      "subject_entity_id": "ENT-026",
      "relationship_type": "is_tūpuna_of",
      "object_entity_id": "ENT-001",
      "historical_context": "Muriwai is a central ancestress of Whakatōhea.",
      "source_references": ["SRC-006", "SRC-021"],
      "verification_status": "multiple_sources_recorded"
    },
    {
      "relationship_id": "REL-019",
      "subject_entity_id": "ENT-027",
      "relationship_type": "is_tūpuna_of",
      "object_entity_id": "ENT-001",
      "historical_context": "Tūtāmure is a central ancestor of Whakatōhea.",
      "source_references": ["SRC-006", "SRC-021"],
      "verification_status": "multiple_sources_recorded"
    },
    {
      "relationship_id": "REL-020",
      "subject_entity_id": "ENT-024",
      "relationship_type": "is_tūpuna_of",
      "object_entity_id": "ENT-001",
      "historical_context": "Tarawa is one of the earliest ancestors of Whakatōhea.",
      "source_references": ["SRC-021", "SRC-022"],
      "verification_status": "multiple_sources_recorded"
    },
    {
      "relationship_id": "REL-021",
      "subject_entity_id": "ENT-025",
      "relationship_type": "is_tūpuna_of",
      "object_entity_id": "ENT-001",
      "historical_context": "Tautūrangi arrived on the Nukutere waka and is an ancestor of Whakatōhea.",
      "source_references": ["SRC-021", "SRC-022"],
      "verification_status": "multiple_sources_recorded"
    },
    {
      "relationship_id": "REL-022",
      "subject_entity_id": "ENT-028",
      "relationship_type": "is_maunga_of",
      "object_entity_id": "ENT-001",
      "historical_context": "Mākeo is the mountain for all hapū of Whakatōhea following raupatu.",
      "source_references": ["SRC-024"],
      "verification_status": "source_supported"
    },
    {
      "relationship_id": "REL-023",
      "subject_entity_id": "ENT-029",
      "relationship_type": "is_maunga_of",
      "object_entity_id": "ENT-003",
      "historical_context": "Tarakeha is the mountain associated with Ngāi Tamahaua.",
      "source_references": ["SRC-024"],
      "verification_status": "source_supported"
    },
    {
      "relationship_id": "REL-024",
      "subject_entity_id": "ENT-030",
      "relationship_type": "is_awa_of",
      "object_entity_id": "ENT-004",
      "historical_context": "Waiaua River is associated with Ngāti Patumoana.",
      "source_references": ["SRC-024"],
      "verification_status": "source_supported"
    },
    {
      "relationship_id": "REL-025",
      "subject_entity_id": "ENT-031",
      "relationship_type": "is_awa_of",
      "object_entity_id": "ENT-006",
      "historical_context": "Waiōweka River is closely associated with Ngāti Ira hapū.",
      "source_references": ["SRC-021"],
      "verification_status": "source_supported"
    },
    {
      "relationship_id": "REL-026",
      "subject_entity_id": "ENT-039",
      "relationship_type": "is_governance_entity_for",
      "object_entity_id": "ENT-001",
      "historical_context": "Te Tāwharau o Te Whakatōhea Trust is the post-settlement governance entity for Whakatōhea.",
      "source_references": ["SRC-017", "SRC-025"],
      "verification_status": "multiple_sources_recorded"
    },
    {
      "relationship_id": "REL-027",
      "subject_entity_id": "ENT-040",
      "relationship_type": "is_iwi_authority_for",
      "object_entity_id": "ENT-001",
      "historical_context": "Te Tauwharau o te Whakatōhea represents Whakatōhea as an iwi authority for RMA purposes.",
      "source_references": ["SRC-017"],
      "verification_status": "source_supported"
    },
    {
      "relationship_id": "REL-028",
      "subject_entity_id": "ENT-041",
      "relationship_type": "is_predecessor_of",
      "object_entity_id": "ENT-039",
      "historical_context": "Whakatōhea Māori Trust Board assets, liabilities, functions, and people transitioned into Te Tāwharau o Te Whakatōhea.",
      "source_references": ["SRC-017"],
      "verification_status": "source_supported"
    }
  ]
}
```

## 3. `assertions.json`

```json
{
  "assertions": [
    {
      "assertion_id": "AST-001",
      "subject_entity_id": "ENT-001",
      "field_or_relationship": "hapū_list",
      "source_specific_statement": "There are six recognised hapū of Whakatōhea: Ngāti Rua, Ngāi Tamahaua, Ngāti Patumoana, Ngāti Ngāhere, Ngāti Ira, and Upokorehe.",
      "source_id": "SRC-001",
      "applicable_period": "1952–present",
      "verification_status": "multiple_sources_recorded"
    },
    {
      "assertion_id": "AST-002",
      "subject_entity_id": "ENT-001",
      "field_or_relationship": "hapū_list",
      "source_specific_statement": "Whakatōhea comprises six hapū: Ngāi Tamahaua, Ngāti Ira, Ngāti Ngahere, Ngāti Patumoana, Ngāti Ruatākena, and Ūpokorehe.",
      "source_id": "SRC-004",
      "applicable_period": "2024",
      "verification_status": "source_supported"
    },
    {
      "assertion_id": "AST-003",
      "subject_entity_id": "ENT-001",
      "field_or_relationship": "marae_list",
      "source_specific_statement": "The following eight marae are active and functional: Omarumutu, Opape, Waiaua, Terere, Opeke, Roimata, Kutarere, and Maromahue.",
      "source_id": "SRC-003",
      "applicable_period": "2022–present",
      "verification_status": "multiple_sources_recorded"
    },
    {
      "assertion_id": "AST-004",
      "subject_entity_id": "ENT-008",
      "field_or_relationship": "wharenui",
      "source_specific_statement": "The ancestral house at Omarumutu marae is named Tūtāmure and the dining room is named Hine-i-kauia.",
      "source_id": "SRC-023",
      "applicable_period": null,
      "verification_status": "source_supported"
    },
    {
      "assertion_id": "AST-005",
      "subject_entity_id": "ENT-010",
      "field_or_relationship": "wharenui",
      "source_specific_statement": "Waiaua Marae includes the Ruamoko meeting house, opened in 1899.",
      "source_id": "SRC-016",
      "applicable_period": "1899–present",
      "verification_status": "source_supported"
    },
    {
      "assertion_id": "AST-006",
      "subject_entity_id": "ENT-015",
      "field_or_relationship": "wharenui",
      "source_specific_statement": "The present wharenui, Te Poho o Kahungunu, was built in 1916. The known builders were Kohiti, Hortiu, Rewiata, and Tikoko Haunui Tamaiti.",
      "source_id": "SRC-018",
      "applicable_period": "1916–present",
      "verification_status": "source_supported"
    },
    {
      "assertion_id": "AST-007",
      "subject_entity_id": "ENT-026",
      "field_or_relationship": "whakapapa",
      "source_specific_statement": "Muriwai arrived on the Mataatua waka. Her famous words 'kia tū whakatāne au i ahau' gave Whakatāne its name.",
      "source_id": "SRC-006",
      "applicable_period": null,
      "verification_status": "multiple_sources_recorded"
    },
    {
      "assertion_id": "AST-008",
      "subject_entity_id": "ENT-027",
      "field_or_relationship": "whakapapa",
      "source_specific_statement": "The union between Tūtāmure and Hineīkauia laid the foundation for the iwi of Whakatōhea on the mana whenua of Te Panenehu and the mana ariki of the Mātaatua waka.",
      "source_id": "SRC-006",
      "applicable_period": null,
      "verification_status": "multiple_sources_recorded"
    },
    {
      "assertion_id": "AST-009",
      "subject_entity_id": "ENT-001",
      "field_or_relationship": "rohe_boundaries",
      "source_specific_statement": "Whakatōhea exercised mana over a 35-km stretch of coastline in the eastern Bay of Plenty, from Ōhiwa Harbour to Ōpape. The western boundary is Maraetōtara at Ōhope, and the eastern boundary is at Tarakeha.",
      "source_id": "SRC-005",
      "applicable_period": "Pre-1865",
      "verification_status": "source_supported"
    },
    {
      "assertion_id": "AST-010",
      "subject_entity_id": "ENT-001",
      "field_or_relationship": "rohe_boundaries",
      "source_specific_statement": "The traditional lands of Whakatōhea commence in the east at Pakihi at the mouth of the river, along the sea coast to the mouth of the Waiōtahe Stream, to the mouth of Ōhiwa Harbour, past Tehoro, on to Maraetōtara.",
      "source_id": "SRC-008",
      "applicable_period": "1920 (evidence given)",
      "verification_status": "source_supported"
    },
    {
      "assertion_id": "AST-011",
      "subject_entity_id": "ENT-028",
      "field_or_relationship": "maunga_association",
      "source_specific_statement": "Mākeo became the mountain for all hapū of the iwi following raupatu, as it was the central geographical feature.",
      "source_id": "SRC-024",
      "applicable_period": "Post-1865",
      "verification_status": "source_supported"
    },
    {
      "assertion_id": "AST-012",
      "subject_entity_id": "ENT-029",
      "field_or_relationship": "maunga_association",
      "source_specific_statement": "Ko Tarakeha te maunga (Tarakeha is the mountain) for Ngāi Tama.",
      "source_id": "SRC-024",
      "applicable_period": null,
      "verification_status": "source_supported"
    },
    {
      "assertion_id": "AST-013",
      "subject_entity_id": "ENT-039",
      "field_or_relationship": "governance_structure",
      "source_specific_statement": "Te Tāwharau o Te Whakatōhea Trust is the post-Treaty settlement governance entity, with a Deed of Settlement signed with the Crown on 27 May 2023.",
      "source_id": "SRC-017",
      "applicable_period": "2023–present",
      "verification_status": "multiple_sources_recorded"
    },
    {
      "assertion_id": "AST-014",
      "subject_entity_id": "ENT-001",
      "field_or_relationship": "population",
      "source_specific_statement": "Whakatōhea has over 16,000 members (2024 parliamentary statement).",
      "source_id": "SRC-004",
      "applicable_period": "2024",
      "verification_status": "source_supported"
    },
    {
      "assertion_id": "AST-015",
      "subject_entity_id": "ENT-001",
      "field_or_relationship": "population",
      "source_specific_statement": "Population: Census 2013: 12,177.",
      "source_id": "SRC-008",
      "applicable_period": "2013",
      "verification_status": "source_supported"
    }
  ]
}
```

## 4. `name_variants.json`

```json
{
  "name_variants": [
    {
      "variant_id": "NV-001",
      "associated_entity_id": "ENT-002",
      "recorded_name": "Ngāti Ruatākena",
      "variant_type": "contemporary_equivalent",
      "historical_context": "Used in 2024 parliamentary statement and Te Ara. Descended from Ruatakena.",
      "source_id": "SRC-004"
    },
    {
      "variant_id": "NV-002",
      "associated_entity_id": "ENT-003",
      "recorded_name": "Ngāi Tama",
      "variant_type": "abbreviation",
      "historical_context": "Abbreviated form of Ngāi Tamahaua.",
      "source_id": "SRC-014"
    },
    {
      "variant_id": "NV-003",
      "associated_entity_id": "ENT-004",
      "recorded_name": "Ngāti Patu",
      "variant_type": "abbreviation",
      "historical_context": "Abbreviated form of Ngāti Patumoana.",
      "source_id": "SRC-014"
    },
    {
      "variant_id": "NV-004",
      "associated_entity_id": "ENT-007",
      "recorded_name": "Te Ūpokorehe",
      "variant_type": "orthographic_variant",
      "historical_context": "Used in 2024 parliamentary statement and Te Ara.",
      "source_id": "SRC-004"
    },
    {
      "variant_id": "NV-005",
      "associated_entity_id": "ENT-011",
      "recorded_name": "Te Rere",
      "variant_type": "orthographic_variant",
      "historical_context": "Used in Te Kāhui Māngai table.",
      "source_id": "SRC-014"
    },
    {
      "variant_id": "NV-006",
      "associated_entity_id": "ENT-012",
      "recorded_name": "Opekerau / Waioeka",
      "variant_type": "alternative_name",
      "historical_context": "Recorded in Te Kāhui Māngai table for Ōpeke marae.",
      "source_id": "SRC-014"
    },
    {
      "variant_id": "NV-007",
      "associated_entity_id": "ENT-001",
      "recorded_name": "Te Whakatōhea",
      "variant_type": "orthographic_variant",
      "historical_context": "Commonly used with the definite article 'Te'.",
      "source_id": "SRC-005"
    },
    {
      "variant_id": "NV-008",
      "associated_entity_id": "ENT-027",
      "recorded_name": "Tutamure",
      "variant_type": "historical_spelling",
      "historical_context": "Used in some Waitangi Tribunal documents without macrons.",
      "source_id": "SRC-006"
    }
  ]
}
```

## 5. `events.json`

```json
{
  "events": [
    {
      "event_id": "EVT-001",
      "event_name": "Arrival of Nukutere waka",
      "description": "The Nukutere waka arrived at Te Rangi, carrying the ancestor Tautūrangi, approximately 26 generations before 1900 (around 1250 AD).",
      "date_or_date_range": "c. 1250 AD",
      "associated_entity_ids": ["ENT-025", "ENT-001"],
      "source_references": ["SRC-006", "SRC-021"]
    },
    {
      "event_id": "EVT-002",
      "event_name": "Arrival of Mataatua waka",
      "description": "The Mataatua waka arrived at Whakatāne, carrying the ancestress Muriwai, approximately nine generations after the Nukutere waka.",
      "date_or_date_range": "c. 14th century",
      "associated_entity_ids": ["ENT-026", "ENT-001"],
      "source_references": ["SRC-006", "SRC-021"]
    },
    {
      "event_id": "EVT-003",
      "event_name": "Battle of Maungakāhia",
      "description": "Tūtāmure led an attack against Ngāti Kahungunu's pā at Maungakāhia to avenge the murder of his sister Tāneroa. His people became known as Te Panenehu ('the buried heads').",
      "date_or_date_range": null,
      "associated_entity_ids": ["ENT-027", "ENT-001"],
      "source_references": ["SRC-023"]
    },
    {
      "event_id": "EVT-004",
      "event_name": "Musket Wars",
      "description": "Whakatōhea were devastated by the Musket Wars of the 1820s. The town of Ōpōtiki was deserted for a decade.",
      "date_or_date_range": "1820s",
      "associated_entity_ids": ["ENT-001"],
      "source_references": ["SRC-002"]
    },
    {
      "event_id": "EVT-005",
      "event_name": "Killing of Carl Völkner",
      "description": "Reverend Carl Sylvius Völkner was killed at Ōpōtiki on 2 March 1865. He was taken from the schooner Eclipse and imprisoned until his fate was decided. The government responded with military force.",
      "date_or_date_range": "2 March 1865",
      "associated_entity_ids": ["ENT-001"],
      "source_references": ["SRC-010", "SRC-013"]
    },
    {
      "event_id": "EVT-006",
      "event_name": "Crown invasion of Ōpōtiki",
      "description": "In 1865, the Crown invaded Ōpōtiki and waged war on Whakatōhea. Crown troops killed many members, including non-combatants, and adopted a scorched earth policy, destroying homes, crops, livestock, and taonga. Pākōwhai settlement was bombarded by a Crown warship, and at least 35 bodies were left desecrated and buried in a mass grave.",
      "date_or_date_range": "1865",
      "associated_entity_ids": ["ENT-001", "ENT-035"],
      "source_references": ["SRC-004", "SRC-010"]
    },
    {
      "event_id": "EVT-007",
      "event_name": "Land confiscation (raupatu)",
      "description": "The Crown confiscated most of Whakatōhea's productive lands, approximately 144,000 acres. Whakatōhea were forced into insufficient reserves, known as the Ōpape Native Reserve.",
      "date_or_date_range": "1865–1866",
      "associated_entity_ids": ["ENT-001"],
      "source_references": ["SRC-009", "SRC-012", "SRC-019"]
    },
    {
      "event_id": "EVT-008",
      "event_name": "Establishment of Ōpape Native Reserve",
      "description": "The Crown established the Ōpape Native Reserve on land confiscated from Ngāti Rua, forcing members of other hapū to relocate there. It was initially used as a place to confine those labelled 'rebels'.",
      "date_or_date_range": "1866",
      "associated_entity_ids": ["ENT-001", "ENT-002"],
      "source_references": ["SRC-009", "SRC-019"]
    },
    {
      "event_id": "EVT-009",
      "event_name": "Whakatōhea Māori Trust Board established",
      "description": "The Whakatōhea Māori Trust Board was formally recognised when the tribe resolved to purchase J.G. Murray's farm on 1 October 1952.",
      "date_or_date_range": "1 October 1952",
      "associated_entity_ids": ["ENT-041"],
      "source_references": ["SRC-017", "SRC-025"]
    },
    {
      "event_id": "EVT-010",
      "event_name": "Whakatōhea Iwi claim lodged with Waitangi Tribunal",
      "description": "Whakatōhea Iwi claim lodged with the Waitangi Tribunal in 1989 (WA 87).",
      "date_or_date_range": "1989",
      "associated_entity_ids": ["ENT-001"],
      "source_references": ["SRC-011"]
    },
    {
      "event_id": "EVT-011",
      "event_name": "Deed of Settlement signed",
      "description": "The Deed of Settlement between Whakatōhea and the Crown was signed on 27 May 2023.",
      "date_or_date_range": "27 May 2023",
      "associated_entity_ids": ["ENT-001", "ENT-039"],
      "source_references": ["SRC-017", "SRC-025"]
    },
    {
      "event_id": "EVT-012",
      "event_name": "Whakatōhea Claims Settlement Act 2024",
      "description": "The Whakatōhea Claims Settlement Act 2024 passed into law, giving effect to the deed of settlement.",
      "date_or_date_range": "2024",
      "associated_entity_ids": ["ENT-001", "ENT-039"],
      "source_references": ["SRC-025"]
    }
  ]
}
```

## 6. `sources.json`

```json
{
  "sources": [
    {
      "source_id": "SRC-001",
      "full_title": "Wai 1750, B040(a) – Ngā Hapū me Ngā Marae o Whakatōhea",
      "author_or_organisation": "Waitangi Tribunal",
      "publication_date": null,
      "source_type": "Waitangi Tribunal document",
      "direct_url": "https://forms.justice.govt.nz/search/Documents/WT/wt_DOC_174924765/Wai 1750, B040(a).pdf",
      "page_section_paragraph_reference": "Sections 4.1, 4.2",
      "access_date": "2026-12-03",
      "relevant_information_supported": "List of six recognised hapū and eight active marae; whakapapa of Muriwai and Tūtāmure.",
      "access_copyright_reuse_restrictions": null
    },
    {
      "source_id": "SRC-002",
      "full_title": "Story: Te Whakatōhea",
      "author_or_organisation": "Ranginui Walker / Te Ara – the Encyclopedia of New Zealand",
      "publication_date": "2005-02-08 (updated 2017-03-01)",
      "source_type": "Encyclopedia entry",
      "direct_url": "https://teara.govt.nz/en/te-whakatohea",
      "page_section_paragraph_reference": "Story summary",
      "access_date": "2026-12-03",
      "relevant_information_supported": "Lands, resources, ancestors, battles, Völkner incident, contemporary hapū list.",
      "access_copyright_reuse_restrictions": null
    },
    {
      "source_id": "SRC-003",
      "full_title": "Wai 2662, A070(a) – Ngā Hapū me Ngā Marae o Whakatōhea",
      "author_or_organisation": "Waitangi Tribunal",
      "publication_date": null,
      "source_type": "Waitangi Tribunal document",
      "direct_url": "https://forms.justice.govt.nz/search/Documents/WT/wt_DOC_130055701/Wai 2662, A070(a).pdf",
      "page_section_paragraph_reference": "Sections 4.1, 4.2",
      "access_date": "2026-12-03",
      "relevant_information_supported": "Six recognised hapū; eight active and functional marae.",
      "access_copyright_reuse_restrictions": null
    },
    {
      "source_id": "SRC-004",
      "full_title": "Whakatōhea Claims Settlement Bill — Second Reading",
      "author_or_organisation": "New Zealand Parliament (Dana Kirkpatrick)",
      "publication_date": "2024-05-22",
      "source_type": "Parliamentary Hansard",
      "direct_url": "https://www.parliament.nz/en/pb/hansard-debates/rhr/combined/HansDeb_20240522_20240522_20",
      "page_section_paragraph_reference": null,
      "access_date": "2026-12-03",
      "relevant_information_supported": "Six hapū; over 16,000 members; 1865 Crown invasion; scorched earth policy; land confiscation.",
      "access_copyright_reuse_restrictions": null
    },
    {
      "source_id": "SRC-005",
      "full_title": "Te Whakatōhea – Lands and resources",
      "author_or_organisation": "Ranginui Walker / Te Ara",
      "publication_date": "2005-02-08 (updated 2017-03-01)",
      "source_type": "Encyclopedia entry",
      "direct_url": "https://teara.govt.nz/en/te-whakatohea/print",
      "page_section_paragraph_reference": "Lands and resources",
      "access_date": "2026-12-03",
      "relevant_information_supported": "Rohe boundaries; Ōhiwa Harbour; rivers; pā sites; food resources.",
      "access_copyright_reuse_restrictions": null
    },
    {
      "source_id": "SRC-006",
      "full_title": "Wai 2662, A069(a) – Whakapapa and Tūpuna",
      "author_or_organisation": "Waitangi Tribunal",
      "publication_date": null,
      "source_type": "Waitangi Tribunal document",
      "direct_url": "https://forms.justice.govt.nz/search/Documents/WT/wt_DOC_206732070/Wai 2662, A069(a).pdf",
      "page_section_paragraph_reference": "Sections 3.1.1–3.1.7",
      "access_date": "2026-12-03",
      "relevant_information_supported": "Whakapapa of Tūtāmure and Muriwai; Nukutere and Mataatua waka; hapū origins.",
      "access_copyright_reuse_restrictions": null
    },
    {
      "source_id": "SRC-007",
      "full_title": "Story: Te Whakatōhea – Ancestors",
      "author_or_organisation": "Ranginui Walker / Te Ara",
      "publication_date": "2005-02-08 (updated 2017-03-01)",
      "source_type": "Encyclopedia entry",
      "direct_url": "https://teara.govt.nz/en/te-whakatohea/page-2",
      "page_section_paragraph_reference": "Ancestors",
      "access_date": "2026-12-03",
      "relevant_information_supported": "Tarawa, Tautūrangi, Muriwai, Tūtāmure.",
      "access_copyright_reuse_restrictions": null
    },
    {
      "source_id": "SRC-008",
      "full_title": "Whakatōhea – Rohe and Boundaries",
      "author_or_organisation": "Te Kāhui Māngai / Te Puni Kōkiri",
      "publication_date": "2025-11-24",
      "source_type": "Government iwi directory",
      "direct_url": "https://www.tkm.govt.nz/iwi/whakatohea",
      "page_section_paragraph_reference": "Rohe map and boundaries",
      "access_date": "2026-12-03",
      "relevant_information_supported": "Rohe boundaries as described in 1920 evidence; population; hapū and marae table; representative organisations.",
      "access_copyright_reuse_restrictions": null
    },
    {
      "source_id": "SRC-009",
      "full_title": "Whakatōhea Claims Settlement Act 2024",
      "author_or_organisation": "New Zealand Legislation",
      "publication_date": "2024-06-04",
      "source_type": "Act of Parliament",
      "direct_url": "https://legislation.govt.nz",
      "page_section_paragraph_reference": null,
      "access_date": "2026-12-03",
      "relevant_information_supported": "Crown acknowledgements; 7,638 acres of Pakihi land; Ōpape Native Reserve.",
      "access_copyright_reuse_restrictions": null
    },
    {
      "source_id": "SRC-010",
      "full_title": "Story: Te Whakatōhea – The killing of Carl Völkner",
      "author_or_organisation": "Ranginui Walker / Te Ara",
      "publication_date": "2005-02-08 (updated 2017-03-01)",
      "source_type": "Encyclopedia entry",
      "direct_url": "https://teara.govt.nz/en/te-whakatohea/page-3",
      "page_section_paragraph_reference": "The killing of Carl Völkner",
      "access_date": "2026-12-03",
      "relevant_information_supported": "Völkner incident; government retaliation; land confiscation.",
      "access_copyright_reuse_restrictions": null
    },
    {
      "source_id": "SRC-011",
      "full_title": "Whakatōhea Iwi claim lodged with the Waitangi Tribunal (WA 87)",
      "author_or_organisation": "Waitangi Tribunal",
      "publication_date": null,
      "source_type": "Waitangi Tribunal document",
      "direct_url": "https://forms.justice.govt.nz",
      "page_section_paragraph_reference": null,
      "access_date": "2026-12-03",
      "relevant_information_supported": "1989 claim; direct negotiations; hapū representation.",
      "access_copyright_reuse_restrictions": null
    },
    {
      "source_id": "SRC-012",
      "full_title": "Goldsmith, Paul; Tuiono, Teanau – Whakatōhea Claims Settlement Bill",
      "author_or_organisation": "New Zealand Parliament",
      "publication_date": "2024-05-28",
      "source_type": "Parliamentary Hansard",
      "direct_url": "https://www.parliament.nz",
      "page_section_paragraph_reference": null,
      "access_date": "2026-12-03",
      "relevant_information_supported": "Confiscation of 144,000 acres; Ōpape Native Reserve; first petition 110 years ago.",
      "access_copyright_reuse_restrictions": null
    },
    {
      "source_id": "SRC-013",
      "full_title": "Biography: Mokomoko",
      "author_or_organisation": "Te Ara – the Encyclopedia of New Zealand",
      "publication_date": null,
      "source_type": "Biography",
      "direct_url": "https://teara.govt.nz",
      "page_section_paragraph_reference": null,
      "access_date": "2026-12-03",
      "relevant_information_supported": "Völkner killed 2 March 1865; Mokomoko accused.",
      "access_copyright_reuse_restrictions": null
    },
    {
      "source_id": "SRC-014",
      "full_title": "Whakatōhea – Hapū, Marae, Wharenui and Location",
      "author_or_organisation": "Te Kāhui Māngai / Te Puni Kōkiri",
      "publication_date": "2025-11-24",
      "source_type": "Government iwi directory",
      "direct_url": "https://www.tkm.govt.nz/iwi/whakatohea",
      "page_section_paragraph_reference": "Hapū / Marae / Wharenui / Location table",
      "access_date": "2026-12-03",
      "relevant_information_supported": "Marae, wharenui, hapū affiliations, and physical addresses.",
      "access_copyright_reuse_restrictions": null
    },
    {
      "source_id": "SRC-015",
      "full_title": "Whakatōhea – Wikipedia",
      "author_or_organisation": "Wikipedia contributors",
      "publication_date": "2026-02-03 (revision)",
      "source_type": "Encyclopedia (open source)",
      "direct_url": "https://en.wikipedia.org/wiki/Whakatōhea",
      "page_section_paragraph_reference": "Hapū and marae table",
      "access_date": "2026-12-03",
      "relevant_information_supported": "Hapū, mountain, river, marae, meeting house, dining hall associations.",
      "access_copyright_reuse_restrictions": "CC BY-SA"
    },
    {
      "source_id": "SRC-016",
      "full_title": "Waiaua – Wikipedia",
      "author_or_organisation": "Wikipedia contributors",
      "publication_date": "2020-10-15",
      "source_type": "Encyclopedia (open source)",
      "direct_url": "https://en.wikipedia.org/wiki/Waiaua",
      "page_section_paragraph_reference": "Marae",
      "access_date": "2026-12-03",
      "relevant_information_supported": "Waiaua Marae, Ruamoko meeting house opened 1899, Ngāti Patumoana.",
      "access_copyright_reuse_restrictions": "CC BY-SA"
    },
    {
      "source_id": "SRC-017",
      "full_title": "Te Kāhui Māngai – Whakatōhea Representative Organisations",
      "author_or_organisation": "Te Puni Kōkiri",
      "publication_date": "2025-11-24",
      "source_type": "Government iwi directory",
      "direct_url": "https://www.tkm.govt.nz/iwi/whakatohea",
      "page_section_paragraph_reference": "Representative Organisations",
      "access_date": "2026-12-03",
      "relevant_information_supported": "Te Tāwharau o Te Whakatōhea Trust (PSGE); Te Tauwharau o te Whakatōhea; Te Upokorehe Iwi Resource Management Team.",
      "access_copyright_reuse_restrictions": null
    },
    {
      "source_id": "SRC-018",
      "full_title": "Maromahue – Māori Maps",
      "author_or_organisation": "Te Potiki National Trust",
      "publication_date": null,
      "source_type": "Māori Maps database",
      "direct_url": "https://maorimaps.com",
      "page_section_paragraph_reference": "Maromahue marae",
      "access_date": "2026-12-03",
      "relevant_information_supported": "Wharenui Te Poho o Kahungunu; wharekai Pouwharekura; Ūpokorehe hapū; built 1916.",
      "access_copyright_reuse_restrictions": null
    },
    {
      "source_id": "SRC-019",
      "full_title": "Waitangi Tribunal – Ōpape Native Reserve",
      "author_or_organisation": "Waitangi Tribunal",
      "publication_date": null,
      "source_type": "Waitangi Tribunal document",
      "direct_url": "https://forms.justice.govt.nz",
      "page_section_paragraph_reference": "Paragraphs 164, 174",
      "access_date": "2026-12-03",
      "relevant_information_supported": "Ōpape Reserve created 1866; used to confine 'rebels'; Ngāti Rua ancestral land.",
      "access_copyright_reuse_restrictions": null
    },
    {
      "source_id": "SRC-020",
      "full_title": "Whakatōhea Digital Library – Upokorehe Collection",
      "author_or_organisation": "Whakatōhea Māori Trust Board / University of Waikato",
      "publication_date": null,
      "source_type": "Digital library",
      "direct_url": "https://dl.whakatohea.co.nz",
      "page_section_paragraph_reference": "Browse collection",
      "access_date": "2026-12-03",
      "relevant_information_supported": "Hand-drawn maps; Maromahue Marae history; place names; Upokorehe history and culture.",
      "access_copyright_reuse_restrictions": "Contact repository"
    },
    {
      "source_id": "SRC-021",
      "full_title": "Whakatōhea – Pre-European History",
      "author_or_organisation": "Wikipedia contributors",
      "publication_date": "2026-02-03",
      "source_type": "Encyclopedia (open source)",
      "direct_url": "https://en.wikipedia.org/wiki/Whakatōhea",
      "page_section_paragraph_reference": "Pre-European history",
      "access_date": "2026-12-03",
      "relevant_information_supported": "Tarawa, Tautūrangi, Muriwai, Tūtāmure; waka; Maungakāhia battle.",
      "access_copyright_reuse_restrictions": "CC BY-SA"
    },
    {
      "source_id": "SRC-022",
      "full_title": "Deed of Trust – Whakatōhea",
      "author_or_organisation": "Te Arawhiti",
      "publication_date": null,
      "source_type": "Crown–iwi deed",
      "direct_url": "https://tearawhiti.govt.nz",
      "page_section_paragraph_reference": "Tīpuna section",
      "access_date": "2026-12-03",
      "relevant_information_supported": "Tūtāmure and Muriwai as tīpuna; Nukutere and Mataatua waka.",
      "access_copyright_reuse_restrictions": null
    },
    {
      "source_id": "SRC-023",
      "full_title": "Whakatōhea – Wikipedia (full article)",
      "author_or_organisation": "Wikipedia contributors",
      "publication_date": "2026-02-03",
      "source_type": "Encyclopedia (open source)",
      "direct_url": "https://en.wikipedia.org/wiki/Whakatōhea",
      "page_section_paragraph_reference": "Ancestors section",
      "access_date": "2026-12-03",
      "relevant_information_supported": "Tūtāmure's attack on Maungakāhia; Poutōtara pā; Omarumutu wharenui names.",
      "access_copyright_reuse_restrictions": "CC BY-SA"
    },
    {
      "source_id": "SRC-024",
      "full_title": "Waitangi Tribunal – Maunga and Awa Associations",
      "author_or_organisation": "Waitangi Tribunal",
      "publication_date": null,
      "source_type": "Waitangi Tribunal document",
      "direct_url": "https://forms.justice.govt.nz",
      "page_section_paragraph_reference": "Sections 3.7.4, 3.7.5",
      "access_date": "2026-12-03",
      "relevant_information_supported": "Mākeo as central mountain; Tarakeha for Ngāi Tama; Waiaua River for Ngāti Patumoana; Mākeo for all hapū post-raupatu.",
      "access_copyright_reuse_restrictions": null
    },
    {
      "source_id": "SRC-025",
      "full_title": "Whakatōhea Settlement – Whakatohea Iwi",
      "author_or_organisation": "Te Tāwharau o Te Whakatōhea",
      "publication_date": null,
      "source_type": "Iwi website",
      "direct_url": "https://www.whakatohea.co.nz",
      "page_section_paragraph_reference": "Settlement and governance",
      "access_date": "2026-12-03",
      "relevant_information_supported": "Deed of Settlement 27 May 2023; PSGE Te Tāwharau o Te Whakatōhea; transition from Trust Board.",
      "access_copyright_reuse_restrictions": null
    }
  ]
}
```

## 7. `coverage.json`

```json
{
  "coverage": {
    "collection_area": "Whakatōhea and the Ōpōtiki region, Eastern Bay of Plenty, New Zealand.",
    "categories_covered": [
      "Iwi and hapū names, variations, and affiliations",
      "Marae, wharenui, and settlements",
      "Geography: maunga, awa, harbour, pā sites",
      "Tūpuna and documented whakapapa relationships",
      "Historical events: Musket Wars, Völkner incident, Crown invasion, land confiscation, settlement",
      "Contemporary organisations: PSGE, iwi authority, Trust Board, hapū RMA group"
    ],
    "iwi_and_hapū_coverage": {
      "iwi": ["Whakatōhea"],
      "hapū": [
        "Ngāti Rua (Ngāti Ruatākena)",
        "Ngāi Tamahaua (Ngāi Tama)",
        "Ngāti Patumoana (Ngāti Patu)",
        "Ngāti Ngāhere",
        "Ngāti Ira (Ngāti Irapuaia)",
        "Upokorehe (Te Ūpokorehe)"
      ]
    },
    "known_gaps": [
      "Detailed whakapapa tables linking all tūpuna to specific hapū are not exhaustively collected; only key relationships are recorded.",
      "Some Waitangi Tribunal and Māori Land Court documents are referenced but not fully ingested due to access limitations.",
      "Pre-1800 historical events are lightly covered; the focus is on documented post-contact events.",
      "Oral histories and hapū-specific kōrero held in private collections are not included."
    ],
    "inaccessible_sources": [
      {
        "source": "Whakatōhea Digital Library – some hand-drawn maps and manuscripts",
        "reason": "Items are digitised but may have access restrictions; only metadata was reviewed."
      },
      {
        "source": "Certain Waitangi Tribunal documents behind authentication",
        "reason": "Some full reports were not directly accessible; references were obtained via secondary citations."
      }
    ],
    "incomplete_records": [
      "Date of arrival for Nukutere and Mataatua waka is approximate and varies by source.",
      "Population figures vary by source and year (12,177 in 2013; over 16,000 in 2024)."
    ],
    "conflicting_descriptions": [
      {
        "issue": "Hapū list",
        "description": "Some sources list 'Ngāti Rua' while others list 'Ngāti Ruatākena'. These are treated as variants of the same hapū, but the relationship is flagged for human verification.",
        "sources": ["SRC-001", "SRC-004"]
      },
      {
        "issue": "Marae list",
        "description": "One source lists 'Terere' and another 'Te Rere'. These are treated as orthographic variants.",
        "sources": ["SRC-003", "SRC-014"]
      }
    ],
    "areas_requiring_later_investigation": [
      "Full whakapapa verification and reconciliation of hapū-specific descent lines.",
      "Detailed mapping of pā sites and wāhi tapu with exact coordinates.",
      "Comparative analysis of Crown and Māori-authored accounts of the 1865 events.",
      "Clarification of the status of additional hapū who may seek recognition under the post-settlement governance entity."
    ]
  }
}
```

---

## Delivery Summary

The seven JSON files above constitute the complete dataset. Each file is valid, machine-readable JSON. All entity IDs, relationship IDs, assertion IDs, variant IDs, event IDs, and source IDs are unique and cross-referenced. Conflicting descriptions (e.g., hapū naming variants) are preserved separately and flagged, not merged. Historical name variants retain their original context. Unsupported assumptions have not been converted into factual records. No collected records have been silently omitted due to limited documentation.

For a packaged download, the seven files can be saved individually and zipped into `maraeai_whakatohea_opotiki_dataset.zip`.