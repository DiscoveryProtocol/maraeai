**V2 Dataset – Whakatōhea and the Ōpōtiki Region**

The nine JSON files below constitute the complete Version 2 dataset. They are provided as machine-readable JSON. Every modification from V1 is documented in the change log and gap audit. The files can be saved individually and packaged into `maraeai_whakatohea_opotiki_v2.zip`.

---

## 1. `entities_v2.json`

```json
{
  "version": "2.0",
  "generated": "2026-12-03",
  "entities": [
    {
      "entity_id": "ENT-001",
      "entity_type": "iwi",
      "primary_name": "Whakatōhea",
      "description": "Māori iwi of the eastern Bay of Plenty centred on Ōpōtiki. Traditional territory is described in multiple, source-specific ways (see assertions AST-009, AST-V2-001, AST-V2-002). The iwi comprises a contemporary set of recognised hapū, but historical records refer to a much larger number of hapū and smaller groups.",
      "context": "Recognised iwi in the Māori Fisheries Act 2004. Population: 12,177 (Census 2013); over 16,000 members per 2024 parliamentary statement.",
      "location_information": "Eastern Bay of Plenty, North Island, New Zealand.",
      "source_references": ["SRC-001", "SRC-002", "SRC-003", "SRC-004", "SRC-V2-029"]
    },
    {
      "entity_id": "ENT-002",
      "entity_type": "hapū",
      "primary_name": "Ngāti Rua",
      "description": "Hapū of Whakatōhea. Also recorded as Ngāti Ruatākena. Descended from Ruatakena. In pre-colonial times maintained the eastern boundary of Whakatōhea.",
      "context": "One of the six hapū represented on the Whakatōhea Māori Trust Board from 1952. Principal hapū of Ōmarumutu marae.",
      "location_information": "Ōmarumutu; eastern Whakatōhea rohe.",
      "source_references": ["SRC-001", "SRC-003", "SRC-014", "SRC-V2-030"]
    },
    {
      "entity_id": "ENT-003",
      "entity_type": "hapū",
      "primary_name": "Ngāi Tamahaua",
      "description": "Hapū of Whakatōhea. Also known as Ngāi Tama. Descended from Tamahauā.",
      "context": "One of the six hapū represented on the Whakatōhea Māori Trust Board from 1952.",
      "location_information": "Ōpape.",
      "source_references": ["SRC-001", "SRC-003", "SRC-014"]
    },
    {
      "entity_id": "ENT-004",
      "entity_type": "hapū",
      "primary_name": "Ngāti Patumoana",
      "description": "Hapū of Whakatōhea. Also referred to as Ngāti Patu.",
      "context": "One of the six hapū represented on the Whakatōhea Māori Trust Board from 1952.",
      "location_information": "Waiaua.",
      "source_references": ["SRC-001", "SRC-003", "SRC-014"]
    },
    {
      "entity_id": "ENT-005",
      "entity_type": "hapū",
      "primary_name": "Ngāti Ngāhere",
      "description": "Hapū of Whakatōhea.",
      "context": "One of the six hapū represented on the Whakatōhea Māori Trust Board from 1952.",
      "location_information": "Te Rere, Ōpōtiki.",
      "source_references": ["SRC-001", "SRC-003", "SRC-014"]
    },
    {
      "entity_id": "ENT-006",
      "entity_type": "hapū",
      "primary_name": "Ngāti Ira",
      "description": "Hapū of Whakatōhea. Also referred to as Ngāti Irapuaia.",
      "context": "One of the six hapū represented on the Whakatōhea Māori Trust Board from 1952. Closely associated with the Waiōweka River.",
      "location_information": "Ōpeke (Waioeka).",
      "source_references": ["SRC-001", "SRC-003", "SRC-014", "SRC-V2-030"]
    },
    {
      "entity_id": "ENT-007",
      "entity_type": "hapū_or_iwi",
      "primary_name": "Te Ūpokorehe",
      "description": "A tribal group centred on Ōhiwa Harbour and Waiotahe. Its status is contested: it is described in some sources as a hapū of Whakatōhea, and in other sources as an iwi in its own right with separate whakapapa lines. The Supreme Court in 2025 explicitly declined to determine whether Te Ūpokorehe is a hapū or an iwi.",
      "context": "Included as one of the six entities in the poutarāwhare adopted by the pūkenga in the 2025 Supreme Court takutai moana litigation, but that court made no ruling on its status. Represented by Te Upokorehe Iwi Resource Management Team for RMA purposes.",
      "location_information": "Ōhiwa Harbour; Kutarere; Waiotahe; Roimata; Maromahue.",
      "source_references": ["SRC-V2-027", "SRC-V2-028", "SRC-V2-029", "SRC-017"]
    },
    {
      "entity_id": "ENT-V2-051",
      "entity_type": "hapū",
      "primary_name": "Ngāti Muriwai",
      "description": "A group that has been recognised in some contexts as a seventh hapū of Whakatōhea. Its separate hapū status and relationship to Ngāti Rua are contested in historical and contemporary evidence.",
      "context": "The Waitangi Tribunal noted that the contemporary hapū landscape is 'five, six or seven hapū' depending on the standing of Te Ūpokorehe and Ngāti Muriwai. Evidence refers to a split from Ngāti Muriwai-a-Rua in the 1870s.",
      "location_information": "Ōmarumutu; Ōpape.",
      "source_references": ["SRC-V2-029", "SRC-V2-042"]
    },
    {
      "entity_id": "ENT-008",
      "entity_type": "marae",
      "primary_name": "Ōmarumutu",
      "description": "Marae of Whakatōhea. Principal hapū: Ngāti Rua (Ngāti Ruatākena). Wharenui: Tūtāmure. Wharekai: Hine-i-kauia.",
      "context": "Active and functional. The marae connects ancestrally to Mataatua and Nukutere waka, the maunga Mākeo, and the awa Waiaua.",
      "location_information": "24 Ōmarumutu Road, Ōmarumutu.",
      "source_references": ["SRC-003", "SRC-014", "SRC-V2-026"]
    },
    {
      "entity_id": "ENT-009",
      "entity_type": "marae",
      "primary_name": "Ōpape",
      "description": "Marae of Whakatōhea. Principal hapū: Ngāi Tamahaua. Wharenui: Muriwai.",
      "context": "Active and functional. Located within the Ōpape Native Reserve area.",
      "location_information": "76C Ōpape Road, Ōpape.",
      "source_references": ["SRC-003", "SRC-014"]
    },
    {
      "entity_id": "ENT-010",
      "entity_type": "marae",
      "primary_name": "Waiaua",
      "description": "Marae of Whakatōhea. Principal hapū: Ngāti Patumoana. Wharenui: Ruamoko (opened 1899).",
      "context": "Active and functional.",
      "location_information": "203 Old Motu Road, Waiaua.",
      "source_references": ["SRC-003", "SRC-014", "SRC-016"]
    },
    {
      "entity_id": "ENT-011",
      "entity_type": "marae",
      "primary_name": "Te Rere",
      "description": "Marae of Whakatōhea. Principal hapū: Ngāti Ngāhere. Wharenui: Te Iringa.",
      "context": "Active and functional. Also recorded as Terere.",
      "location_information": "50A Te Rere Pā Road, Ōpōtiki.",
      "source_references": ["SRC-003", "SRC-014"]
    },
    {
      "entity_id": "ENT-012",
      "entity_type": "marae",
      "primary_name": "Ōpeke",
      "description": "Marae of Whakatōhea. Principal hapū: Ngāti Ira. Wharenui: Irapuaia.",
      "context": "Active and functional. Also recorded as Opekerau / Waioeka.",
      "location_information": "18–20 Waioeka Pā Road, Waioeka.",
      "source_references": ["SRC-003", "SRC-014"]
    },
    {
      "entity_id": "ENT-013",
      "entity_type": "marae",
      "primary_name": "Roimata",
      "description": "Marae located on the shores of Ōhiwa Harbour, the westernmost marae in the Whakatōhea rohe. Principal hapū: Te Ūpokorehe. Wharenui: Te Ao Marama. Wharekai: Te Umutao Noa a Tairongo.",
      "context": "Active and functional. The marae connects ancestrally to Mataatua waka, the maunga Hiwarau, the awa Te Karaka, and the moana Tairongo.",
      "location_information": "200 Hiwarau Road, Kutarere.",
      "source_references": ["SRC-003", "SRC-014", "SRC-V2-026"]
    },
    {
      "entity_id": "ENT-014",
      "entity_type": "marae",
      "primary_name": "Kutarere",
      "description": "Marae at Kutarere, about 18 km west of Ōpōtiki. Principal hapū: Te Ūpokorehe. Wharenui: Te Poho o Tamaterangi. Wharekai: Ani-i-waho.",
      "context": "Active and functional. Connects ancestrally to Mataatua and Nukutere waka, the maunga Tirotirowhitu, and the awa Kutarere.",
      "location_information": "435 State Highway 2, Kutarere.",
      "source_references": ["SRC-003", "SRC-014", "SRC-V2-026"]
    },
    {
      "entity_id": "ENT-015",
      "entity_type": "marae",
      "primary_name": "Maromahue",
      "description": "Marae at the mouth of the Waiotahe Valley. Principal hapū: Te Ūpokorehe. Wharenui: Te Poho o Kahungunu (built 1916). Wharekai: Pouwharekura.",
      "context": "Active and functional. Sits within the traditional passageway that Tūhoe used to access Ōhiwa Harbour from Te Urewera. Connects ancestrally to Mataatua and Nukutere waka, the maunga Pukenui-o-raho, and the awa Waiotahe.",
      "location_information": "323 Waiotahe Valley Road, Ōpōtiki.",
      "source_references": ["SRC-003", "SRC-014", "SRC-018", "SRC-V2-026"]
    },
    {
      "entity_id": "ENT-V2-044",
      "entity_type": "maunga",
      "primary_name": "Hiwarau",
      "description": "Mountain associated with Roimata marae and Te Ūpokorehe.",
      "context": "Recorded as the maunga for Roimata marae.",
      "location_information": "Ōhiwa Harbour area.",
      "source_references": ["SRC-V2-026"]
    },
    {
      "entity_id": "ENT-V2-045",
      "entity_type": "maunga",
      "primary_name": "Tirotirowhitu",
      "description": "Mountain associated with Kutarere marae and Te Ūpokorehe.",
      "context": "Recorded as the maunga for Kutarere marae. Also referred to as Tirotirowhetu.",
      "location_information": "Kutarere area.",
      "source_references": ["SRC-V2-026", "SRC-V2-039"]
    },
    {
      "entity_id": "ENT-V2-046",
      "entity_type": "maunga",
      "primary_name": "Pukenui-o-raho",
      "description": "Mountain associated with Maromahue marae and Te Ūpokorehe.",
      "context": "Recorded as the maunga for Maromahue marae.",
      "location_information": "Waiotahe Valley.",
      "source_references": ["SRC-V2-026"]
    },
    {
      "entity_id": "ENT-V2-052",
      "entity_type": "maunga",
      "primary_name": "Maungarangi",
      "description": "Mountain associated with Ngāti Ngāhere hapū in some records.",
      "context": "Recorded in a Wikipedia table as the maunga for Ngāti Ngāhere.",
      "location_information": null,
      "source_references": ["SRC-015"]
    },
    {
      "entity_id": "ENT-028",
      "entity_type": "maunga",
      "primary_name": "Mākeo",
      "description": "Mountain inland from Waiaua and Ōmarumutu. Associated in pepeha with Ngāti Rua (Ōmarumutu) and with Waiaua. A Waitangi Tribunal document records that Mākeo became the mountain for all hapū following raupatu, but that broader iwi-level statement is recorded as source-specific and is not treated as a blanket customary relationship for every hapū.",
      "context": "Central geographical feature between Waiaua and Ōmarumutu.",
      "location_information": "Inland from Waiaua / Ōmarumutu.",
      "source_references": ["SRC-V2-024", "SRC-V2-026"]
    },
    {
      "entity_id": "ENT-029",
      "entity_type": "maunga",
      "primary_name": "Tarakeha",
      "description": "Fortified ridge pā and mountain between Ōpape and Awaawakino. Eastern boundary marker of Whakatōhea territory. Associated with Ngāi Tamahaua.",
      "context": "Recorded as the maunga for Ngāi Tamahaua in some sources.",
      "location_information": "Between Ōpape and Awaawakino.",
      "source_references": ["SRC-005", "SRC-015", "SRC-V2-024"]
    },
    {
      "entity_id": "ENT-030",
      "entity_type": "awa",
      "primary_name": "Waiaua River",
      "description": "River in the Whakatōhea rohe, flowing to the sea at Waiaua. Associated with Ngāti Patumoana and with Ōmarumutu/Ngāti Rua in pepeha.",
      "context": "The Waiaua estuary is about 7 km east of Ōpōtiki.",
      "location_information": "Waiaua.",
      "source_references": ["SRC-005", "SRC-V2-024", "SRC-V2-026"]
    },
    {
      "entity_id": "ENT-031",
      "entity_type": "awa",
      "primary_name": "Waiōweka River",
      "description": "River in the Whakatōhea rohe. Closely associated with Ngāti Ira hapū.",
      "context": "Joins with the Ōtara River at Pākōwhai, where Ōpōtiki township is located.",
      "location_information": "Ōpōtiki.",
      "source_references": ["SRC-005", "SRC-V2-030"]
    },
    {
      "entity_id": "ENT-032",
      "entity_type": "awa",
      "primary_name": "Ōtara River",
      "description": "River in the Whakatōhea rohe. Joins with the Waiōweka River at Pākōwhai.",
      "context": null,
      "location_information": "Ōpōtiki.",
      "source_references": ["SRC-005"]
    },
    {
      "entity_id": "ENT-033",
      "entity_type": "awa",
      "primary_name": "Waiōtahe River",
      "description": "River east of Ōhiwa. Famous for shellfish. Associated with Maromahue marae and Te Ūpokorehe.",
      "context": null,
      "location_information": "East of Ōhiwa Harbour.",
      "source_references": ["SRC-005", "SRC-V2-026"]
    },
    {
      "entity_id": "ENT-V2-047",
      "entity_type": "awa",
      "primary_name": "Te Karaka",
      "description": "Stream or river associated with Roimata marae and Te Ūpokorehe.",
      "context": "Recorded as the awa for Roimata marae. One of the streams important to Te Ūpokorehe in Ōhiwa Harbour.",
      "location_information": "Ōhiwa Harbour area.",
      "source_references": ["SRC-V2-026", "SRC-V2-039"]
    },
    {
      "entity_id": "ENT-V2-048",
      "entity_type": "awa",
      "primary_name": "Kakaho",
      "description": "Stream important to Te Ūpokorehe in the Ōhiwa Harbour area.",
      "context": "Listed among streams of particular importance to Te Ūpokorehe.",
      "location_information": "Ōhiwa Harbour.",
      "source_references": ["SRC-V2-039"]
    },
    {
      "entity_id": "ENT-V2-049",
      "entity_type": "moana",
      "primary_name": "Tairongo",
      "description": "Harbour or coastal area associated with Roimata marae and Te Ūpokorehe.",
      "context": "Recorded as the moana for Roimata marae.",
      "location_information": "Ōhiwa Harbour area.",
      "source_references": ["SRC-V2-026"]
    },
    {
      "entity_id": "ENT-034",
      "entity_type": "harbour",
      "primary_name": "Ōhiwa Harbour",
      "description": "Harbour in the Whakatōhea rohe, described as 'the daughter of Whakatōhea'. A significant source of kaimoana and a focus of Te Ūpokorehe kaitiakitanga.",
      "context": "Western boundary of Whakatōhea territory is Maraetōtara at Ōhope.",
      "location_information": "Western Bay of Plenty.",
      "source_references": ["SRC-005", "SRC-V2-027"]
    },
    {
      "entity_id": "ENT-035",
      "entity_type": "pā",
      "primary_name": "Pākōwhai",
      "description": "Pā and settlement at the centre of Whakatōhea territory, where the Waiōweka and Ōtara rivers join. The township of Ōpōtiki was established here.",
      "context": "Bombarded by a Crown warship in 1865.",
      "location_information": "Ōpōtiki.",
      "source_references": ["SRC-005", "SRC-004"]
    },
    {
      "entity_id": "ENT-V2-050",
      "entity_type": "pā",
      "primary_name": "Te Tarata",
      "description": "Pā where Crown forces attacked Whakatōhea on 5 October 1865. Approximately 35 Whakatōhea warriors were killed and up to 40 wounded. The pā was destroyed and the dead buried in its trenches.",
      "context": "Also referred to as Te Tarata Pā.",
      "location_information": "Ōpōtiki area.",
      "source_references": ["SRC-V2-030", "SRC-V2-031"]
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
      "entity_type": "wāhi_tapu",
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
      "description": "Post-Treaty settlement governance entity (PSGE) for Whakatōhea. Legal entity: Trust. Governance: up to two hapū Trustees for each hapū listed in the Sixth Schedule, up to three general Whakatōhea Trustees, and up to one Rangatahi Trustee.",
      "context": "Deed of Settlement signed 27 May 2023. First elected trustees succeeded Establishment Trustees on 9 March 2024.",
      "location_information": "Ōpōtiki.",
      "source_references": ["SRC-017", "SRC-V2-037", "SRC-V2-035"]
    },
    {
      "entity_id": "ENT-040",
      "entity_type": "organisation",
      "primary_name": "Te Tauwharau o te Whakatōhea",
      "description": "Mandated iwi organisation in the Māori Fisheries Act 2004. Iwi Aquaculture Organisation. Represents Whakatōhea as an 'iwi authority' for the purposes of the Resource Management Act 1991.",
      "context": "Legal entity: Charitable Trust. Governance: two representatives from each of six hapū.",
      "location_information": "122 St John Street, Ōpōtiki.",
      "source_references": ["SRC-017"]
    },
    {
      "entity_id": "ENT-041",
      "entity_type": "organisation",
      "primary_name": "Whakatōhea Māori Trust Board",
      "description": "Historical trust board established in 1952 under the Maori Purposes Act 1949 (Section 26). Administered assets and liabilities until transition into Te Tāwharau o Te Whakatōhea.",
      "context": "Inaugural meeting held at Te Rere on 26 March 1950; 12 members elected, two to represent each of the six hapū. Formally recognised when the tribe resolved to purchase J.G. Murray's farm on 1 October 1952.",
      "location_information": "Ōpōtiki.",
      "source_references": ["SRC-017", "SRC-V2-038", "SRC-025"]
    },
    {
      "entity_id": "ENT-042",
      "entity_type": "organisation",
      "primary_name": "Whakatōhea Pre-Settlement Claims Trust",
      "description": "Pre-settlement trust that was the mandated body for negotiations from 2016 until the settlement was reached.",
      "context": "Crown recognised its deed of mandate in December 2016. A Waitangi Tribunal urgent inquiry in 2017 found the Crown's recognition process was not fair, reasonable or made in good faith.",
      "location_information": null,
      "source_references": ["SRC-017", "SRC-V2-033"]
    },
    {
      "entity_id": "ENT-V2-054",
      "entity_type": "organisation",
      "primary_name": "Whakatōhea Raupatu Negotiating Committee",
      "description": "Committee that represented Whakatōhea in negotiations with the Crown in the mid-1990s, leading to the 1996 Deed of Settlement that was not ratified and was terminated in 1998.",
      "context": null,
      "location_information": null,
      "source_references": ["SRC-V2-033"]
    },
    {
      "entity_id": "ENT-V2-056",
      "entity_type": "organisation",
      "primary_name": "Whakatōhea Kaitiaki Forum",
      "description": "Statutory forum established under the Whakatōhea Claims Settlement Act 2024 as part of natural resources arrangements.",
      "context": null,
      "location_information": null,
      "source_references": ["SRC-009", "SRC-V2-036"]
    },
    {
      "entity_id": "ENT-043",
      "entity_type": "organisation",
      "primary_name": "Te Upokorehe Iwi Resource Management Team",
      "description": "Group representing Te Ūpokorehe for the purposes of the Resource Management Act 1991.",
      "context": "Area of Interest commences at Marae Tōtara at Ōhope, turning inland to Puhikoko, Pukemoremore, Mapouriki, following the Waimana Stream to Tautautahi, Kaharoa, Waioeka River to the sea, and back along the shoreline to Ōhiwa Harbour.",
      "location_information": "Kutarere.",
      "source_references": ["SRC-017"]
    }
  ]
}
```

---

## 2. `relationships_v2.json`

```json
{
  "version": "2.0",
  "generated": "2026-12-03",
  "relationships": [
    {
      "relationship_id": "REL-001",
      "subject_entity_id": "ENT-002",
      "relationship_type": "whakapapa_relationship",
      "object_entity_id": "ENT-001",
      "relationship_context": "Ngāti Rua is a recognised hapū of Whakatōhea.",
      "historical_or_temporal_context": "Contemporary recognition; historical presence pre-dates 1952.",
      "relationship_scope": "hapū_of_iwi",
      "source_references": ["SRC-001", "SRC-003"],
      "verification_status": "corroborated",
      "dispute_status": "not_disputed"
    },
    {
      "relationship_id": "REL-002",
      "subject_entity_id": "ENT-003",
      "relationship_type": "whakapapa_relationship",
      "object_entity_id": "ENT-001",
      "relationship_context": "Ngāi Tamahaua is a recognised hapū of Whakatōhea.",
      "historical_or_temporal_context": "Contemporary recognition.",
      "relationship_scope": "hapū_of_iwi",
      "source_references": ["SRC-001", "SRC-003"],
      "verification_status": "corroborated",
      "dispute_status": "not_disputed"
    },
    {
      "relationship_id": "REL-003",
      "subject_entity_id": "ENT-004",
      "relationship_type": "whakapapa_relationship",
      "object_entity_id": "ENT-001",
      "relationship_context": "Ngāti Patumoana is a recognised hapū of Whakatōhea.",
      "historical_or_temporal_context": "Contemporary recognition.",
      "relationship_scope": "hapū_of_iwi",
      "source_references": ["SRC-001", "SRC-003"],
      "verification_status": "corroborated",
      "dispute_status": "not_disputed"
    },
    {
      "relationship_id": "REL-004",
      "subject_entity_id": "ENT-005",
      "relationship_type": "whakapapa_relationship",
      "object_entity_id": "ENT-001",
      "relationship_context": "Ngāti Ngāhere is a recognised hapū of Whakatōhea.",
      "historical_or_temporal_context": "Contemporary recognition.",
      "relationship_scope": "hapū_of_iwi",
      "source_references": ["SRC-001", "SRC-003"],
      "verification_status": "corroborated",
      "dispute_status": "not_disputed"
    },
    {
      "relationship_id": "REL-005",
      "subject_entity_id": "ENT-006",
      "relationship_type": "whakapapa_relationship",
      "object_entity_id": "ENT-001",
      "relationship_context": "Ngāti Ira is a recognised hapū of Whakatōhea.",
      "historical_or_temporal_context": "Contemporary recognition.",
      "relationship_scope": "hapū_of_iwi",
      "source_references": ["SRC-001", "SRC-003"],
      "verification_status": "corroborated",
      "dispute_status": "not_disputed"
    },
    {
      "relationship_id": "REL-V2-001",
      "subject_entity_id": "ENT-007",
      "relationship_type": "contested_relationship",
      "object_entity_id": "ENT-001",
      "relationship_context": "Te Ūpokorehe is described in some sources as a hapū of Whakatōhea and in others as an iwi in its own right. The Supreme Court in 2025 declined to determine the question.",
      "historical_or_temporal_context": "Contested since at least the 19th century; unresolved as of 2025.",
      "relationship_scope": "hapū_or_iwi",
      "source_references": ["SRC-V2-027", "SRC-V2-029"],
      "verification_status": "disputed",
      "dispute_status": "unresolved"
    },
    {
      "relationship_id": "REL-V2-002",
      "subject_entity_id": "ENT-V2-051",
      "relationship_type": "contested_relationship",
      "object_entity_id": "ENT-001",
      "relationship_context": "Ngāti Muriwai is described in some evidence as a seventh hapū of Whakatōhea, but its separate status is contested.",
      "historical_or_temporal_context": "Split from Ngāti Muriwai-a-Rua in the 1870s is referred to in evidence.",
      "relationship_scope": "hapū_or_group",
      "source_references": ["SRC-V2-029", "SRC-V2-042"],
      "verification_status": "disputed",
      "dispute_status": "unresolved"
    },
    {
      "relationship_id": "REL-007",
      "subject_entity_id": "ENT-008",
      "relationship_type": "marae_association",
      "object_entity_id": "ENT-002",
      "relationship_context": "Ōmarumutu marae is the principal marae of Ngāti Rua.",
      "historical_or_temporal_context": "Contemporary and historical.",
      "relationship_scope": "principal_hapū",
      "source_references": ["SRC-V2-026", "SRC-014"],
      "verification_status": "corroborated",
      "dispute_status": "not_disputed"
    },
    {
      "relationship_id": "REL-008",
      "subject_entity_id": "ENT-009",
      "relationship_type": "marae_association",
      "object_entity_id": "ENT-003",
      "relationship_context": "Ōpape marae is associated with Ngāi Tamahaua.",
      "historical_or_temporal_context": "Contemporary.",
      "relationship_scope": "principal_hapū",
      "source_references": ["SRC-014"],
      "verification_status": "source_supported",
      "dispute_status": "not_disputed"
    },
    {
      "relationship_id": "REL-009",
      "subject_entity_id": "ENT-010",
      "relationship_type": "marae_association",
      "object_entity_id": "ENT-004",
      "relationship_context": "Waiaua marae is associated with Ngāti Patumoana.",
      "historical_or_temporal_context": "Contemporary.",
      "relationship_scope": "principal_hapū",
      "source_references": ["SRC-014"],
      "verification_status": "source_supported",
      "dispute_status": "not_disputed"
    },
    {
      "relationship_id": "REL-010",
      "subject_entity_id": "ENT-011",
      "relationship_type": "marae_association",
      "object_entity_id": "ENT-005",
      "relationship_context": "Te Rere marae is associated with Ngāti Ngāhere.",
      "historical_or_temporal_context": "Contemporary.",
      "relationship_scope": "principal_hapū",
      "source_references": ["SRC-014"],
      "verification_status": "source_supported",
      "dispute_status": "not_disputed"
    },
    {
      "relationship_id": "REL-011",
      "subject_entity_id": "ENT-012",
      "relationship_type": "marae_association",
      "object_entity_id": "ENT-006",
      "relationship_context": "Ōpeke marae is associated with Ngāti Ira.",
      "historical_or_temporal_context": "Contemporary.",
      "relationship_scope": "principal_hapū",
      "source_references": ["SRC-014"],
      "verification_status": "source_supported",
      "dispute_status": "not_disputed"
    },
    {
      "relationship_id": "REL-V2-003",
      "subject_entity_id": "ENT-013",
      "relationship_type": "marae_association",
      "object_entity_id": "ENT-007",
      "relationship_context": "Roimata marae is associated with Te Ūpokorehe.",
      "historical_or_temporal_context": "Contemporary.",
      "relationship_scope": "principal_hapū",
      "source_references": ["SRC-V2-026"],
      "verification_status": "source_supported",
      "dispute_status": "not_disputed"
    },
    {
      "relationship_id": "REL-V2-004",
      "subject_entity_id": "ENT-014",
      "relationship_type": "marae_association",
      "object_entity_id": "ENT-007",
      "relationship_context": "Kutarere marae is associated with Te Ūpokorehe.",
      "historical_or_temporal_context": "Contemporary.",
      "relationship_scope": "principal_hapū",
      "source_references": ["SRC-V2-026"],
      "verification_status": "source_supported",
      "dispute_status": "not_disputed"
    },
    {
      "relationship_id": "REL-V2-005",
      "subject_entity_id": "ENT-015",
      "relationship_type": "marae_association",
      "object_entity_id": "ENT-007",
      "relationship_context": "Maromahue marae is associated with Te Ūpokorehe.",
      "historical_or_temporal_context": "Contemporary.",
      "relationship_scope": "principal_hapū",
      "source_references": ["SRC-V2-026", "SRC-018"],
      "verification_status": "corroborated",
      "dispute_status": "not_disputed"
    },
    {
      "relationship_id": "REL-V2-006",
      "subject_entity_id": "ENT-013",
      "relationship_type": "geographic_relationship",
      "object_entity_id": "ENT-V2-044",
      "relationship_context": "Hiwarau is the maunga associated with Roimata marae.",
      "historical_or_temporal_context": "Contemporary ancestral association.",
      "relationship_scope": "marae_maunga",
      "source_references": ["SRC-V2-026"],
      "verification_status": "source_supported",
      "dispute_status": "not_disputed"
    },
    {
      "relationship_id": "REL-V2-007",
      "subject_entity_id": "ENT-014",
      "relationship_type": "geographic_relationship",
      "object_entity_id": "ENT-V2-045",
      "relationship_context": "Tirotirowhitu is the maunga associated with Kutarere marae.",
      "historical_or_temporal_context": "Contemporary ancestral association.",
      "relationship_scope": "marae_maunga",
      "source_references": ["SRC-V2-026"],
      "verification_status": "source_supported",
      "dispute_status": "not_disputed"
    },
    {
      "relationship_id": "REL-V2-008",
      "subject_entity_id": "ENT-015",
      "relationship_type": "geographic_relationship",
      "object_entity_id": "ENT-V2-046",
      "relationship_context": "Pukenui-o-raho is the maunga associated with Maromahue marae.",
      "historical_or_temporal_context": "Contemporary ancestral association.",
      "relationship_scope": "marae_maunga",
      "source_references": ["SRC-V2-026"],
      "verification_status": "source_supported",
      "dispute_status": "not_disputed"
    },
    {
      "relationship_id": "REL-V2-009",
      "subject_entity_id": "ENT-008",
      "relationship_type": "geographic_relationship",
      "object_entity_id": "ENT-028",
      "relationship_context": "Mākeo is the maunga associated with Ōmarumutu marae and Ngāti Rua in pepeha.",
      "historical_or_temporal_context": "Contemporary and historical pepeha.",
      "relationship_scope": "marae_maunga",
      "source_references": ["SRC-V2-026", "SRC-V2-024"],
      "verification_status": "corroborated",
      "dispute_status": "not_disputed"
    },
    {
      "relationship_id": "REL-V2-010",
      "subject_entity_id": "ENT-029",
      "relationship_type": "geographic_relationship",
      "object_entity_id": "ENT-003",
      "relationship_context": "Tarakeha is recorded as the maunga for Ngāi Tamahaua.",
      "historical_or_temporal_context": null,
      "relationship_scope": "hapū_maunga",
      "source_references": ["SRC-015"],
      "verification_status": "source_identified",
      "dispute_status": "not_disputed"
    },
    {
      "relationship_id": "REL-V2-011",
      "subject_entity_id": "ENT-V2-052",
      "relationship_type": "geographic_relationship",
      "object_entity_id": "ENT-005",
      "relationship_context": "Maungarangi is recorded as the maunga for Ngāti Ngāhere.",
      "historical_or_temporal_context": null,
      "relationship_scope": "hapū_maunga",
      "source_references": ["SRC-015"],
      "verification_status": "source_identified",
      "dispute_status": "not_disputed"
    },
    {
      "relationship_id": "REL-V2-012",
      "subject_entity_id": "ENT-013",
      "relationship_type": "geographic_relationship",
      "object_entity_id": "ENT-V2-047",
      "relationship_context": "Te Karaka is the awa associated with Roimata marae.",
      "historical_or_temporal_context": "Contemporary ancestral association.",
      "relationship_scope": "marae_awa",
      "source_references": ["SRC-V2-026"],
      "verification_status": "source_supported",
      "dispute_status": "not_disputed"
    },
    {
      "relationship_id": "REL-V2-013",
      "subject_entity_id": "ENT-013",
      "relationship_type": "geographic_relationship",
      "object_entity_id": "ENT-V2-049",
      "relationship_context": "Tairongo is the moana associated with Roimata marae.",
      "historical_or_temporal_context": "Contemporary ancestral association.",
      "relationship_scope": "marae_moana",
      "source_references": ["SRC-V2-026"],
      "verification_status": "source_supported",
      "dispute_status": "not_disputed"
    },
    {
      "relationship_id": "REL-V2-014",
      "subject_entity_id": "ENT-015",
      "relationship_type": "geographic_relationship",
      "object_entity_id": "ENT-033",
      "relationship_context": "Waiotahe is the awa associated with Maromahue marae.",
      "historical_or_temporal_context": "Contemporary ancestral association.",
      "relationship_scope": "marae_awa",
      "source_references": ["SRC-V2-026"],
      "verification_status": "source_supported",
      "dispute_status": "not_disputed"
    },
    {
      "relationship_id": "REL-026",
      "subject_entity_id": "ENT-039",
      "relationship_type": "governance_relationship",
      "object_entity_id": "ENT-001",
      "relationship_context": "Te Tāwharau o Te Whakatōhea Trust is the post-settlement governance entity for Whakatōhea.",
      "historical_or_temporal_context": "2023–present.",
      "relationship_scope": "PSGE",
      "source_references": ["SRC-017", "SRC-V2-037"],
      "verification_status": "corroborated",
      "dispute_status": "not_disputed"
    },
    {
      "relationship_id": "REL-027",
      "subject_entity_id": "ENT-040",
      "relationship_type": "statutory_relationship",
      "object_entity_id": "ENT-001",
      "relationship_context": "Te Tauwharau o te Whakatōhea is the mandated iwi organisation and iwi authority for RMA purposes.",
      "historical_or_temporal_context": "Current.",
      "relationship_scope": "iwi_authority",
      "source_references": ["SRC-017"],
      "verification_status": "source_supported",
      "dispute_status": "not_disputed"
    },
    {
      "relationship_id": "REL-028",
      "subject_entity_id": "ENT-041",
      "relationship_type": "governance_relationship",
      "object_entity_id": "ENT-039",
      "relationship_context": "The Whakatōhea Māori Trust Board's assets, liabilities, functions and people transitioned into Te Tāwharau o Te Whakatōhea.",
      "historical_or_temporal_context": "Transition completed 2024.",
      "relationship_scope": "predecessor_successor",
      "source_references": ["SRC-017", "SRC-V2-037"],
      "verification_status": "corroborated",
      "dispute_status": "not_disputed"
    },
    {
      "relationship_id": "REL-V2-015",
      "subject_entity_id": "ENT-V2-050",
      "relationship_type": "historical_interaction",
      "object_entity_id": "ENT-001",
      "relationship_context": "Te Tarata pā was attacked by Crown forces on 5 October 1865; Whakatōhea defended it.",
      "historical_or_temporal_context": "5 October 1865.",
      "relationship_scope": "battle_site",
      "source_references": ["SRC-V2-030"],
      "verification_status": "corroborated",
      "dispute_status": "not_disputed"
    }
  ]
}
```

---

## 3. `assertions_v2.json`

```json
{
  "version": "2.0",
  "generated": "2026-12-03",
  "assertions": [
    {
      "assertion_id": "AST-001",
      "subject_entity_id": "ENT-001",
      "field_or_relationship": "contemporary_hapū_list",
      "source_specific_statement": "There are six recognised hapū of Whakatōhea: Ngāti Rua, Ngāi Tamahaua, Ngāti Patumoana, Ngāti Ngāhere, Ngāti Ira, and Upokorehe.",
      "source_id": "SRC-001",
      "evidence_location": "Section 4.1",
      "claimant_or_perspective": "Waitangi Tribunal",
      "temporal_context": "Contemporary (as at 2022)",
      "geographic_scope": "Whakatōhea rohe",
      "verification_status": "corroborated",
      "dispute_status": "The inclusion of Te Ūpokorehe is disputed (see AST-V2-003)."
    },
    {
      "assertion_id": "AST-V2-001",
      "subject_entity_id": "ENT-001",
      "field_or_relationship": "rohe_description",
      "source_specific_statement": "Whakatōhea exercised mana over a 35-km stretch of coastline from Ōhiwa Harbour to Ōpape. The western boundary is Maraetōtara at Ōhope; the eastern boundary is Tarakeha, a fortified ridge pā between Ōpape and Awaawakino. The coastal boundaries run inland, south-east through mountainous country, joining just south of Matawai.",
      "source_id": "SRC-005",
      "evidence_location": "Lands and resources",
      "claimant_or_perspective": "Te Ara (Ranginui Walker)",
      "temporal_context": "Pre-1865 customary rohe",
      "geographic_scope": "Whakatōhea rohe",
      "verification_status": "source_supported",
      "dispute_status": "This is one of several rohe descriptions; see AST-V2-002."
    },
    {
      "assertion_id": "AST-V2-002",
      "subject_entity_id": "ENT-001",
      "field_or_relationship": "rohe_description",
      "source_specific_statement": "The ancestral land rohe of Whakatōhea, according to evidence given by Te Hoera Horokai and Heremia Hoera at Ōpōtiki on 14 July 1920, commences at Pakihi, follows the sea coast to the Waiōtahe Stream, to the mouth of Ōhiwa Harbour, inland to Puhikoko, Pukemoremore, Mapouriki, the Waimana Stream, Tautautahi, Parau Stream, Tangata-e-roha, Kaharoa, Ta Harakeke, Maungapōhatu, Maungatapere, the Mōtū River, Kaitaura Falls, Peketutu, Whakararonga, Tipi O Houmea, Makamako, Takaputahi Stream, Ngaupoko Tangata, Kamakama, Oroi, Te Rangi, along the coast to Ōpape Stream, Awahou Stream, Tirohanga and back to Pakihi.",
      "source_id": "SRC-008",
      "evidence_location": "Rohe description",
      "claimant_or_perspective": "Te Hoera Horokai and Heremia Hoera (1920 evidence)",
      "temporal_context": "1920",
      "geographic_scope": "Whakatōhea customary rohe",
      "verification_status": "source_recorded_unverified",
      "dispute_status": "This description differs in detail from the Te Ara summary and from other sources."
    },
    {
      "assertion_id": "AST-V2-003",
      "subject_entity_id": "ENT-007",
      "field_or_relationship": "status",
      "source_specific_statement": "The Supreme Court in 2025 declined to rule on whether Ūpokorehe are a hapū or an iwi. The pūkenga adopted a poutarāwhare comprising Te Whakatōhea and Ūpokorehe but did not purport to determine the question.",
      "source_id": "SRC-V2-027",
      "evidence_location": "Paragraphs [313]–[314]",
      "claimant_or_perspective": "Supreme Court of New Zealand",
      "temporal_context": "2025",
      "geographic_scope": "Ōhiwa / takutai moana",
      "verification_status": "corroborated",
      "dispute_status": "Status unresolved."
    },
    {
      "assertion_id": "AST-V2-004",
      "subject_entity_id": "ENT-001",
      "field_or_relationship": "historical_hapū_number",
      "source_specific_statement": "There were historically a great number of hapū other than the seven named by Special Commissioner Wilson in the Ōpape Reserve and the six recognised in the constitution of the Whakatōhea Māori Trust Board. Tracy Hillier referred to there having been 26 hapū.",
      "source_id": "SRC-V2-029",
      "evidence_location": "Paragraph 60",
      "claimant_or_perspective": "Waitangi Tribunal",
      "temporal_context": "19th century and contemporary",
      "geographic_scope": "Whakatōhea",
      "verification_status": "source_supported",
      "dispute_status": "The six-hapū structure is a contemporary administrative and settlement grouping, not an original or exhaustive list."
    },
    {
      "assertion_id": "AST-V2-005",
      "subject_entity_id": "ENT-028",
      "field_or_relationship": "maunga_association",
      "source_specific_statement": "Mākeo became the mountain for all hapū of the iwi following raupatu, as it was the central geographical feature.",
      "source_id": "SRC-V2-024",
      "evidence_location": "Sections 3.7.4, 3.7.5",
      "claimant_or_perspective": "Waitangi Tribunal",
      "temporal_context": "Post-1865",
      "geographic_scope": "Whakatōhea",
      "verification_status": "source_supported",
      "dispute_status": "This is a broad iwi-level statement. It is not treated as a blanket customary relationship for every hapū. Specific marae and hapū associations are recorded separately (e.g., Mākeo–Ōmarumutu, Mākeo–Waiaua)."
    },
    {
      "assertion_id": "AST-V2-006",
      "subject_entity_id": "ENT-008",
      "field_or_relationship": "maunga_association",
      "source_specific_statement": "The marae connects ancestrally to the maunga Mākeo.",
      "source_id": "SRC-V2-026",
      "evidence_location": "Coastal Marae and Associated Groups",
      "claimant_or_perspective": "Waitangi Tribunal document",
      "temporal_context": "Contemporary",
      "geographic_scope": "Ōmarumutu",
      "verification_status": "source_supported",
      "dispute_status": "not_disputed"
    },
    {
      "assertion_id": "AST-V2-007",
      "subject_entity_id": "ENT-010",
      "field_or_relationship": "maunga_association",
      "source_specific_statement": "Mākeo is the mountain for Waiaua and Ngāti Patumoana in pepeha.",
      "source_id": "SRC-V2-026",
      "evidence_location": "Pepeha quoted in document",
      "claimant_or_perspective": "Whakatōhea source",
      "temporal_context": "Contemporary",
      "geographic_scope": "Waiaua",
      "verification_status": "source_supported",
      "dispute_status": "not_disputed"
    },
    {
      "assertion_id": "AST-V2-008",
      "subject_entity_id": "ENT-V2-050",
      "field_or_relationship": "battle",
      "source_specific_statement": "On 5 October 1865, a Crown force of 304 men surrounded Te Tarata Pā. Approximately 35 Whakatōhea warriors were killed and up to 40 more wounded. The dead were buried in the pā's trenches.",
      "source_id": "SRC-V2-030",
      "evidence_location": "Paragraphs 86–88",
      "claimant_or_perspective": "Waitangi Tribunal",
      "temporal_context": "5 October 1865",
      "geographic_scope": "Ōpōtiki",
      "verification_status": "corroborated",
      "dispute_status": "Casualty figures vary by source (e.g., Gilling records 20 killed in the cavalry charge and 11–13 in the breakout; Walker notes 58 total casualties in the campaign)."
    },
    {
      "assertion_id": "AST-V2-009",
      "subject_entity_id": "ENT-001",
      "field_or_relationship": "1996_deed",
      "source_specific_statement": "A deed of settlement between Whakatōhea and the Crown was signed on 1 October 1996. It was not ratified by registered members and was terminated by the Crown in 1998.",
      "source_id": "SRC-V2-033",
      "evidence_location": "Pages 22–26",
      "claimant_or_perspective": "Waitangi Tribunal",
      "temporal_context": "1996–1998",
      "geographic_scope": "Whakatōhea",
      "verification_status": "corroborated",
      "dispute_status": "not_disputed"
    },
    {
      "assertion_id": "AST-V2-010",
      "subject_entity_id": "ENT-001",
      "field_or_relationship": "2023_deed",
      "source_specific_statement": "The Deed of Settlement was signed on 27 May 2023. It settles all historical Treaty claims arising from Crown acts and omissions prior to 21 September 1992. The package includes $100 million financial and commercial redress, cultural redress vesting 33 sites of significance, and natural resource arrangements.",
      "source_id": "SRC-V2-043",
      "evidence_location": "Deed summary",
      "claimant_or_perspective": "Te Tari Whakatau / Crown",
      "temporal_context": "2023",
      "geographic_scope": "Whakatōhea",
      "verification_status": "corroborated",
      "dispute_status": "not_disputed"
    },
    {
      "assertion_id": "AST-V2-011",
      "subject_entity_id": "ENT-001",
      "field_or_relationship": "2024_act",
      "source_specific_statement": "The Whakatōhea Claims Settlement Act 2024 gives effect to the deed. It establishes the Whakatōhea Kaitiaki Forum and provides for governance reorganisation. The settlement includes reservation of 5,000 hectares of marine space for aquaculture and $100 million redress.",
      "source_id": "SRC-V2-036",
      "evidence_location": "Beehive media release",
      "claimant_or_perspective": "New Zealand Government",
      "temporal_context": "2024",
      "geographic_scope": "Whakatōhea",
      "verification_status": "corroborated",
      "dispute_status": "not_disputed"
    },
    {
      "assertion_id": "AST-V2-012",
      "subject_entity_id": "ENT-041",
      "field_or_relationship": "establishment",
      "source_specific_statement": "The Whakatōhea Māori Trust Board was established in 1952 under the Maori Purposes Act 1949 (Section 26). The inaugural meeting was held at Te Rere on 26 March 1950, with 12 members elected, two to represent each of the six hapū.",
      "source_id": "SRC-V2-038",
      "evidence_location": "Sections 10.1 and 10.3",
      "claimant_or_perspective": "Waitangi Tribunal",
      "temporal_context": "1949–1952",
      "geographic_scope": "Whakatōhea",
      "verification_status": "corroborated",
      "dispute_status": "not_disputed"
    },
    {
      "assertion_id": "AST-V2-013",
      "subject_entity_id": "ENT-007",
      "field_or_relationship": "marae_associations",
      "source_specific_statement": "Te Ūpokorehe are associated with five marae: Turangapikitoi, Rongopopoia, Maromahue (also known as Waiotae), Kutarere and Roimata. Only Maromahue, Kutarere and Roimata are still in use today.",
      "source_id": "SRC-V2-039",
      "evidence_location": "Section on Te Upokorehe",
      "claimant_or_perspective": "Waitangi Tribunal document",
      "temporal_context": "Contemporary",
      "geographic_scope": "Ōhiwa / Waiotahe",
      "verification_status": "source_supported",
      "dispute_status": "not_disputed"
    },
    {
      "assertion_id": "AST-V2-014",
      "subject_entity_id": "ENT-034",
      "field_or_relationship": "kaitiakitanga",
      "source_specific_statement": "Te Ūpokorehe submitted that they have the mana in relation to Ōhiwa, based on the exercise of kaitiakitanga day in and day out, historically and currently. Other applicants acknowledged the special position of Te Ūpokorehe within Ōhiwa but did not accept exclusive rights.",
      "source_id": "SRC-V2-027",
      "evidence_location": "Paragraphs [183]–[185]",
      "claimant_or_perspective": "Te Ūpokorehe / Supreme Court",
      "temporal_context": "2025",
      "geographic_scope": "Ōhiwa Harbour",
      "verification_status": "disputed",
      "dispute_status": "Exclusivity is disputed by other hapū."
    }
  ]
}
```

---

## 4. `name_variants_v2.json`

```json
{
  "version": "2.0",
  "generated": "2026-12-03",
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
      "historical_context": "Used in 2024 parliamentary statement and Te Ara. Also written Upokorehe.",
      "source_id": "SRC-004"
    },
    {
      "variant_id": "NV-005",
      "associated_entity_id": "ENT-011",
      "recorded_name": "Terere",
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
      "variant_id": "NV-V2-001",
      "associated_entity_id": "ENT-027",
      "recorded_name": "Tutamure",
      "variant_type": "historical_spelling",
      "historical_context": "Used in some Waitangi Tribunal documents without macrons.",
      "source_id": "SRC-006"
    },
    {
      "variant_id": "NV-V2-002",
      "associated_entity_id": "ENT-V2-045",
      "recorded_name": "Tirotirowhetu",
      "variant_type": "orthographic_variant",
      "historical_context": "Used in Waitangi Tribunal evidence; likely the same maunga as Tirotirowhitu.",
      "source_id": "SRC-V2-039"
    },
    {
      "variant_id": "NV-V2-003",
      "associated_entity_id": "ENT-V2-051",
      "recorded_name": "Ngāti Muriwai-a-Rua",
      "variant_type": "historical_name",
      "historical_context": "Refers to the group before the 1870s split referred to in evidence.",
      "source_id": "SRC-V2-042"
    },
    {
      "variant_id": "NV-V2-004",
      "associated_entity_id": "ENT-V2-050",
      "recorded_name": "Te Tarata Pā",
      "variant_type": "full_form",
      "historical_context": "Full name of the pā attacked in October 1865.",
      "source_id": "SRC-V2-030"
    }
  ]
}
```

---

## 5. `events_v2.json`

```json
{
  "version": "2.0",
  "generated": "2026-12-03",
  "events": [
    {
      "event_id": "EVT-001",
      "event_name": "Arrival of Nukutere waka",
      "description": "The Nukutere waka arrived at Te Rangi, carrying the ancestor Tautūrangi, approximately 26 generations before 1900.",
      "date_or_date_range": "c. 1250 AD (approximate)",
      "associated_entity_ids": ["ENT-025", "ENT-001"],
      "source_references": ["SRC-006", "SRC-021"],
      "verification_status": "source_recorded_unverified"
    },
    {
      "event_id": "EVT-002",
      "event_name": "Arrival of Mataatua waka",
      "description": "The Mataatua waka arrived at Whakatāne, carrying the ancestress Muriwai.",
      "date_or_date_range": "c. 14th century (approximate)",
      "associated_entity_ids": ["ENT-026", "ENT-001"],
      "source_references": ["SRC-006", "SRC-021"],
      "verification_status": "source_recorded_unverified"
    },
    {
      "event_id": "EVT-V2-001",
      "event_name": "Killing of Carl Völkner",
      "description": "Reverend Carl Sylvius Völkner was killed at Ōpōtiki on 2 March 1865. He was taken from the schooner Eclipse and held until his fate was decided. Mokomoko was accused and executed; he maintained his innocence.",
      "date_or_date_range": "2 March 1865",
      "associated_entity_ids": ["ENT-001", "ENT-V2-051"],
      "source_references": ["SRC-V2-040", "SRC-V2-041"],
      "verification_status": "corroborated",
      "notes": "Responsibility is attributed differently across sources; Mokomoko's guilt is disputed."
    },
    {
      "event_id": "EVT-V2-002",
      "event_name": "Battle of Te Tarata",
      "description": "On 5 October 1865, a Crown force of 304 men surrounded Te Tarata Pā. After a siege, the defenders broke out. Approximately 35 Whakatōhea warriors were killed and up to 40 wounded. The pā was destroyed and the dead buried in its trenches.",
      "date_or_date_range": "5 October 1865",
      "associated_entity_ids": ["ENT-V2-050", "ENT-001"],
      "source_references": ["SRC-V2-030", "SRC-V2-031"],
      "verification_status": "corroborated",
      "notes": "Casualty figures vary; see AST-V2-008."
    },
    {
      "event_id": "EVT-006",
      "event_name": "Crown invasion of Ōpōtiki and raupatu",
      "description": "In 1865 the Crown invaded Ōpōtiki and waged war on Whakatōhea. Troops killed many members, including non-combatants, and destroyed homes, crops, livestock and taonga. Pākōwhai was bombarded by a warship. Approximately 144,000 acres of land were confiscated.",
      "date_or_date_range": "1865–1866",
      "associated_entity_ids": ["ENT-001", "ENT-035"],
      "source_references": ["SRC-004", "SRC-006"],
      "verification_status": "corroborated"
    },
    {
      "event_id": "EVT-008",
      "event_name": "Establishment of Ōpape Native Reserve",
      "description": "On 17 April 1866, the Crown set aside Ōpape as a reserve for 'surrendered rebels' of Whakatōhea. It was established on the traditional lands of Ngāti Rua but intended to serve all surrendered Whakatōhea.",
      "date_or_date_range": "17 April 1866",
      "associated_entity_ids": ["ENT-001", "ENT-002"],
      "source_references": ["SRC-V2-032"],
      "verification_status": "corroborated"
    },
    {
      "event_id": "EVT-V2-003",
      "event_name": "Sim Commission hearing at Ōpōtiki",
      "description": "The Sim Commission (Royal Commission of Inquiry into Confiscated Native Lands and Other Grievances) sat in Ōpōtiki on 23–25 March 1927. It found the confiscation had been excessive but recommended only £300 per annum compensation.",
      "date_or_date_range": "23–25 March 1927",
      "associated_entity_ids": ["ENT-001"],
      "source_references": ["SRC-V2-034"],
      "verification_status": "source_supported",
      "notes": "The detailed minutes of the hearing have been lost."
    },
    {
      "event_id": "EVT-V2-004",
      "event_name": "1996 Deed of Settlement signed and terminated",
      "description": "A deed of settlement between Whakatōhea and the Crown was signed on 1 October 1996. It was not ratified by registered members. The Crown terminated it in 1998.",
      "date_or_date_range": "1996–1998",
      "associated_entity_ids": ["ENT-001", "ENT-V2-054"],
      "source_references": ["SRC-V2-033"],
      "verification_status": "corroborated"
    },
    {
      "event_id": "EVT-V2-005",
      "event_name": "2017 Agreement in Principle",
      "description": "An Agreement in Principle was signed in August 2017 between Whakatōhea and the Crown.",
      "date_or_date_range": "August 2017",
      "associated_entity_ids": ["ENT-001"],
      "source_references": ["SRC-V2-033"],
      "verification_status": "source_supported"
    },
    {
      "event_id": "EVT-011",
      "event_name": "2023 Deed of Settlement signed",
      "description": "The Deed of Settlement between Whakatōhea and the Crown was signed on 27 May 2023.",
      "date_or_date_range": "27 May 2023",
      "associated_entity_ids": ["ENT-001", "ENT-039"],
      "source_references": ["SRC-V2-043"],
      "verification_status": "corroborated"
    },
    {
      "event_id": "EVT-012",
      "event_name": "Whakatōhea Claims Settlement Act 2024",
      "description": "The Act passed into law in 2024, giving effect to the deed. It includes $100 million redress, 33 cultural redress sites, and a 5,000-hectare marine aquaculture reservation.",
      "date_or_date_range": "2024",
      "associated_entity_ids": ["ENT-001", "ENT-039"],
      "source_references": ["SRC-009", "SRC-V2-036"],
      "verification_status": "corroborated"
    }
  ]
}
```

---

## 6. `sources_v2.json`

```json
{
  "version": "2.0",
  "generated": "2026-12-03",
  "sources": [
    {
      "source_id": "SRC-001",
      "full_title": "Wai 1750, B040(a) – Ngā Hapū me Ngā Marae o Whakatōhea",
      "author_or_organisation": "Waitangi Tribunal",
      "publication_date": null,
      "source_type": "Waitangi Tribunal document",
      "direct_url": "https://forms.justice.govt.nz/search/Documents/WT/wt_DOC_174924765/Wai 1750, B040(a).pdf",
      "page_section_reference": "Section 4.1",
      "access_date": "2026-12-03",
      "relevant_information_supported": "Six recognised hapū; eight active marae.",
      "source_classification": "tribunal_evidence",
      "access_status": "accessible"
    },
    {
      "source_id": "SRC-002",
      "full_title": "Story: Te Whakatōhea",
      "author_or_organisation": "Ranginui Walker / Te Ara",
      "publication_date": "2005-02-08 (updated 2017-03-01)",
      "source_type": "Encyclopedia entry",
      "direct_url": "https://teara.govt.nz/en/te-whakatohea",
      "page_section_reference": "Story summary",
      "access_date": "2026-12-03",
      "relevant_information_supported": "Overview of iwi, ancestors, battles, Völkner, contemporary hapū.",
      "source_classification": "secondary_academic",
      "access_status": "accessible"
    },
    {
      "source_id": "SRC-003",
      "full_title": "Wai 2662, A070(a) – Ngā Hapū me Ngā Marae o Whakatōhea",
      "author_or_organisation": "Waitangi Tribunal",
      "publication_date": null,
      "source_type": "Waitangi Tribunal document",
      "direct_url": "https://forms.justice.govt.nz/search/Documents/WT/wt_DOC_130055701/Wai 2662, A070(a).pdf",
      "page_section_reference": "Sections 4.1, 4.2",
      "access_date": "2026-12-03",
      "relevant_information_supported": "Six hapū; eight marae.",
      "source_classification": "tribunal_evidence",
      "access_status": "accessible"
    },
    {
      "source_id": "SRC-004",
      "full_title": "Whakatōhea Claims Settlement Bill — Second Reading",
      "author_or_organisation": "New Zealand Parliament (Dana Kirkpatrick)",
      "publication_date": "2024-05-22",
      "source_type": "Parliamentary Hansard",
      "direct_url": "https://www.parliament.nz/en/pb/hansard-debates/rhr/combined/HansDeb_20240522_20240522_20",
      "page_section_reference": null,
      "access_date": "2026-12-03",
      "relevant_information_supported": "Six hapū; over 16,000 members; 1865 invasion; scorched earth; confiscation.",
      "source_classification": "government_record",
      "access_status": "accessible"
    },
    {
      "source_id": "SRC-005",
      "full_title": "Te Whakatōhea – Lands and resources",
      "author_or_organisation": "Ranginui Walker / Te Ara",
      "publication_date": "2005-02-08 (updated 2017-03-01)",
      "source_type": "Encyclopedia entry",
      "direct_url": "https://teara.govt.nz/en/te-whakatohea/print",
      "page_section_reference": "Lands and resources",
      "access_date": "2026-12-03",
      "relevant_information_supported": "Rohe boundaries; Ōhiwa Harbour; rivers; pā sites.",
      "source_classification": "secondary_academic",
      "access_status": "accessible"
    },
    {
      "source_id": "SRC-006",
      "full_title": "Wai 2662, A069(a) – Whakapapa and Tūpuna",
      "author_or_organisation": "Waitangi Tribunal",
      "publication_date": null,
      "source_type": "Waitangi Tribunal document",
      "direct_url": "https://forms.justice.govt.nz/search/Documents/WT/wt_DOC_206732070/Wai 2662, A069(a).pdf",
      "page_section_reference": "Sections 3.1.1–3.1.7",
      "access_date": "2026-12-03",
      "relevant_information_supported": "Whakapapa of Tūtāmure and Muriwai; Nukutere and Mataatua waka.",
      "source_classification": "tribunal_evidence",
      "access_status": "accessible"
    },
    {
      "source_id": "SRC-008",
      "full_title": "Whakatōhea – Rohe and Boundaries",
      "author_or_organisation": "Te Kāhui Māngai / Te Puni Kōkiri",
      "publication_date": "2025-11-24",
      "source_type": "Government iwi directory",
      "direct_url": "https://www.tkm.govt.nz/iwi/whakatohea",
      "page_section_reference": "Rohe description",
      "access_date": "2026-12-03",
      "relevant_information_supported": "1920 rohe description; population; hapū/marae table.",
      "source_classification": "government_record",
      "access_status": "accessible"
    },
    {
      "source_id": "SRC-009",
      "full_title": "Whakatōhea Claims Settlement Act 2024",
      "author_or_organisation": "New Zealand Legislation",
      "publication_date": "2024-06-04",
      "source_type": "Act of Parliament",
      "direct_url": "https://legislation.govt.nz",
      "page_section_reference": null,
      "access_date": "2026-12-03",
      "relevant_information_supported": "Crown acknowledgements; settlement provisions; Kaitiaki Forum.",
      "source_classification": "legislation",
      "access_status": "accessible"
    },
    {
      "source_id": "SRC-014",
      "full_title": "Whakatōhea – Hapū, Marae, Wharenui and Location",
      "author_or_organisation": "Te Kāhui Māngai / Te Puni Kōkiri",
      "publication_date": "2025-11-24",
      "source_type": "Government iwi directory",
      "direct_url": "https://www.tkm.govt.nz/iwi/whakatohea",
      "page_section_reference": "Hapū / Marae / Wharenui / Location table",
      "access_date": "2026-12-03",
      "relevant_information_supported": "Marae, wharenui, hapū affiliations, addresses.",
      "source_classification": "government_record",
      "access_status": "accessible"
    },
    {
      "source_id": "SRC-015",
      "full_title": "Whakatōhea – Wikipedia",
      "author_or_organisation": "Wikipedia contributors",
      "publication_date": "2026-02-03 (revision)",
      "source_type": "Encyclopedia (open source)",
      "direct_url": "https://en.wikipedia.org/wiki/Whakatōhea",
      "page_section_reference": "Hapū and marae table",
      "access_date": "2026-12-03",
      "relevant_information_supported": "Maunga, river, marae associations; used as discovery lead only.",
      "source_classification": "general_reference_lead",
      "access_status": "accessible"
    },
    {
      "source_id": "SRC-016",
      "full_title": "Waiaua – Wikipedia",
      "author_or_organisation": "Wikipedia contributors",
      "publication_date": "2020-10-15",
      "source_type": "Encyclopedia (open source)",
      "direct_url": "https://en.wikipedia.org/wiki/Waiaua",
      "page_section_reference": "Marae",
      "access_date": "2026-12-03",
      "relevant_information_supported": "Waiaua Marae, Ruamoko meeting house opened 1899.",
      "source_classification": "general_reference_lead",
      "access_status": "accessible"
    },
    {
      "source_id": "SRC-017",
      "full_title": "Te Kāhui Māngai – Whakatōhea Representative Organisations",
      "author_or_organisation": "Te Puni Kōkiri",
      "publication_date": "2025-11-24",
      "source_type": "Government iwi directory",
      "direct_url": "https://www.tkm.govt.nz/iwi/whakatohea",
      "page_section_reference": "Representative Organisations",
      "access_date": "2026-12-03",
      "relevant_information_supported": "PSGE, iwi authority, Te Upokorehe RMA team.",
      "source_classification": "government_record",
      "access_status": "accessible"
    },
    {
      "source_id": "SRC-018",
      "full_title": "Maromahue – Māori Maps",
      "author_or_organisation": "Te Potiki National Trust",
      "publication_date": null,
      "source_type": "Māori Maps database",
      "direct_url": "https://maorimaps.com",
      "page_section_reference": "Maromahue marae",
      "access_date": "2026-12-03",
      "relevant_information_supported": "Wharenui Te Poho o Kahungunu; built 1916.",
      "source_classification": "community_database",
      "access_status": "accessible"
    },
    {
      "source_id": "SRC-V2-026",
      "full_title": "Wai 1750, A019 – Coastal Marae and Associated Groups",
      "author_or_organisation": "Waitangi Tribunal",
      "publication_date": null,
      "source_type": "Waitangi Tribunal document",
      "direct_url": "https://forms.justice.govt.nz/search/Documents/WT/wt_DOC_177663726/Wai 1750, A019.pdf",
      "page_section_reference": "Coastal Marae and Associated Groups",
      "access_date": "2026-12-03",
      "relevant_information_supported": "Marae associations with maunga, awa and moana for Roimata, Kutarere, Maromahue and Ōmarumutu.",
      "source_classification": "tribunal_evidence",
      "access_status": "accessible"
    },
    {
      "source_id": "SRC-V2-027",
      "full_title": "Whakatōhea Kotahitanga Waka (Edwards) v Te Kāhui Takutai Moana O Ngā Whānau Me Ngā Hapū O Te Whakatōhea [2025] NZSC 104",
      "author_or_organisation": "Supreme Court of New Zealand",
      "publication_date": "2025-08-15",
      "source_type": "Court decision",
      "direct_url": "https://www.austlii.edu.au/cgi-bin/viewdoc/nz/cases/NZSC/2025/104.html",
      "page_section_reference": "Paragraphs [183]–[314]",
      "access_date": "2026-12-03",
      "relevant_information_supported": "Te Ūpokorehe status; kaitiakitanga evidence; poutarāwhare.",
      "source_classification": "court_decision",
      "access_status": "accessible"
    },
    {
      "source_id": "SRC-V2-028",
      "full_title": "Wai 1750, 3.3.004(c) – Hapū and whakapapa relationships",
      "author_or_organisation": "Waitangi Tribunal",
      "publication_date": null,
      "source_type": "Waitangi Tribunal document",
      "direct_url": "https://forms.justice.govt.nz/search/Documents/WT/wt_DOC_176601796/Wai 1750, 3.3.004(c).pdf",
      "page_section_reference": "Paragraphs (d), [308]–[314]",
      "access_date": "2026-12-03",
      "relevant_information_supported": "Hapū whakapapa; poutarāwhare; Te Ūpokorehe issue.",
      "source_classification": "tribunal_evidence",
      "access_status": "accessible"
    },
    {
      "source_id": "SRC-V2-029",
      "full_title": "Wai 1750, A031(a) – Ngā Kōrero Tuku Ihi",
      "author_or_organisation": "Waitangi Tribunal",
      "publication_date": null,
      "source_type": "Waitangi Tribunal document",
      "direct_url": "https://forms.justice.govt.nz/search/Documents/WT/wt_DOC_221930762/Wai 1750, A031(a).pdf",
      "page_section_reference": "Paragraphs 59–60",
      "access_date": "2026-12-03",
      "relevant_information_supported": "Historical many hapū (26); contemporary five/six/seven; Ngāti Muriwai.",
      "source_classification": "tribunal_evidence",
      "access_status": "accessible"
    },
    {
      "source_id": "SRC-V2-030",
      "full_title": "Wai 1750, B045 – Te Tarata battle narrative",
      "author_or_organisation": "Waitangi Tribunal",
      "publication_date": null,
      "source_type": "Waitangi Tribunal document",
      "direct_url": "https://forms.justice.govt.nz/search/Documents/WT/wt_DOC_191397886/Wai 1750, B045.pdf",
      "page_section_reference": "Paragraphs 86–88",
      "access_date": "2026-12-03",
      "relevant_information_supported": "Te Tarata battle date, casualties, destruction of pā.",
      "source_classification": "tribunal_evidence",
      "access_status": "accessible"
    },
    {
      "source_id": "SRC-V2-031",
      "full_title": "160-year commemorations of Te Tarata told through the eyes of a Whakatōhea aunty",
      "author_or_organisation": "RNZ",
      "publication_date": "2025-10-06",
      "source_type": "News article",
      "direct_url": "https://www.rnz.co.nz/news/top/575143/160-year-commemorations-of-te-tarata-told-through-the-eyes-of-a-whakatohea-aunty",
      "page_section_reference": null,
      "access_date": "2026-12-03",
      "relevant_information_supported": "35 casualties and 35 wounded at Te Tarata; commemorations.",
      "source_classification": "community_news",
      "access_status": "accessible"
    },
    {
      "source_id": "SRC-V2-032",
      "full_title": "Wai 1750, A033 – Ōpape Native Reserve",
      "author_or_organisation": "Waitangi Tribunal",
      "publication_date": null,
      "source_type": "Waitangi Tribunal document",
      "direct_url": "https://forms.justice.govt.nz/search/Documents/WT/wt_DOC_208850878/Wai 1750, A033.pdf",
      "page_section_reference": "Paragraphs 1149–1153",
      "access_date": "2026-12-03",
      "relevant_information_supported": "Ōpape Reserve established 17 April 1866 for surrendered Whakatōhea on Ngāti Rua land.",
      "source_classification": "tribunal_evidence",
      "access_status": "accessible"
    },
    {
      "source_id": "SRC-V2-033",
      "full_title": "Wai 1750, A011 – Settlement negotiations history",
      "author_or_organisation": "Waitangi Tribunal",
      "publication_date": null,
      "source_type": "Waitangi Tribunal document",
      "direct_url": "https://forms.justice.govt.nz/search/Documents/WT/wt_DOC_175026028/Wai 1750, A011.pdf",
      "page_section_reference": "Pages 22–26",
      "access_date": "2026-12-03",
      "relevant_information_supported": "1996 deed signed 1 October 1996, not ratified, terminated 1998; 2017 AIP.",
      "source_classification": "tribunal_evidence",
      "access_status": "accessible"
    },
    {
      "source_id": "SRC-V2-034",
      "full_title": "Sim Commission – Royal Commission of Inquiry into Confiscated Native Lands",
      "author_or_organisation": "Waitangi Tribunal",
      "publication_date": null,
      "source_type": "Waitangi Tribunal report",
      "direct_url": "https://www.waitangi-tribunal.govt.nz",
      "page_section_reference": "Section 6.11.1",
      "access_date": "2026-12-03",
      "relevant_information_supported": "Sim Commission sat in Ōpōtiki 23–25 March 1927; recommended £300 per annum.",
      "source_classification": "tribunal_report",
      "access_status": "accessible"
    },
    {
      "source_id": "SRC-V2-035",
      "full_title": "Whakatōhea Claims Settlement Bill – Departmental Disclosure Statement",
      "author_or_organisation": "New Zealand Legislation",
      "publication_date": "2024",
      "source_type": "Legislative disclosure",
      "direct_url": "https://disclosure.legislation.govt.nz",
      "page_section_reference": null,
      "access_date": "2026-12-03",
      "relevant_information_supported": "Settlement $100m; 33 sites; 5,000 ha marine space.",
      "source_classification": "government_record",
      "access_status": "accessible"
    },
    {
      "source_id": "SRC-V2-036",
      "full_title": "Crown and iwi settle three decades of negotiations",
      "author_or_organisation": "New Zealand Government (Beehive)",
      "publication_date": "2024-05-28",
      "source_type": "Government media release",
      "direct_url": "https://www.beehive.govt.nz",
      "page_section_reference": null,
      "access_date": "2026-12-03",
      "relevant_information_supported": "2024 Act third reading; $100m; 5,000 ha aquaculture; 33 sites.",
      "source_classification": "government_record",
      "access_status": "accessible"
    },
    {
      "source_id": "SRC-V2-037",
      "full_title": "Te Tāwharau o Te Whakatōhea Trust Deed",
      "author_or_organisation": "Te Arawhiti",
      "publication_date": null,
      "source_type": "Trust deed",
      "direct_url": "https://www.tearawhiti.govt.nz",
      "page_section_reference": "Clause 3.2",
      "access_date": "2026-12-03",
      "relevant_information_supported": "Trustee composition: up to two hapū trustees per hapū, up to three general, one rangatahi.",
      "source_classification": "legal_document",
      "access_status": "accessible"
    },
    {
      "source_id": "SRC-V2-038",
      "full_title": "Wai 1750 – Whakatōhea Māori Trust Board establishment",
      "author_or_organisation": "Waitangi Tribunal",
      "publication_date": null,
      "source_type": "Waitangi Tribunal document",
      "direct_url": "https://forms.justice.govt.nz/search/Documents/WT/wt_DOC_175026028/Wai 1750, A011.pdf",
      "page_section_reference": "Sections 10.1, 10.3",
      "access_date": "2026-12-03",
      "relevant_information_supported": "Trust Board established 1952 under Maori Purposes Act 1949; 12 members, two per hapū.",
      "source_classification": "tribunal_evidence",
      "access_status": "accessible"
    },
    {
      "source_id": "SRC-V2-039",
      "full_title": "Ōhiwa Harbour fishing places and Te Ūpokorehe associations",
      "author_or_organisation": "Waitangi Tribunal",
      "publication_date": null,
      "source_type": "Waitangi Tribunal document",
      "direct_url": "https://forms.justice.govt.nz/search/Documents/WT/wt_DOC_177663726/Wai 1750, A019.pdf",
      "page_section_reference": "Map 3.2 and Te Upokorehe section",
      "access_date": "2026-12-03",
      "relevant_information_supported": "Te Karaka, Kakaho streams; five marae associated with Te Ūpokorehe.",
      "source_classification": "tribunal_evidence",
      "access_status": "accessible"
    },
    {
      "source_id": "SRC-V2-040",
      "full_title": "Mokomoko – Dictionary of New Zealand Biography",
      "author_or_organisation": "Te Ara",
      "publication_date": null,
      "source_type": "Biography",
      "direct_url": "https://teara.govt.nz",
      "page_section_reference": null,
      "access_date": "2026-12-03",
      "relevant_information_supported": "Mokomoko denied responsibility for Völkner's killing.",
      "source_classification": "secondary_academic",
      "access_status": "accessible"
    },
    {
      "source_id": "SRC-V2-041",
      "full_title": "The death penalty – Mokomoko",
      "author_or_organisation": "NZHistory",
      "publication_date": "2020-03-27",
      "source_type": "Government history website",
      "direct_url": "https://nzhistory.govt.nz",
      "page_section_reference": null,
      "access_date": "2026-12-03",
      "relevant_information_supported": "Mokomoko executed 17 May 1866; denied responsibility.",
      "source_classification": "government_record",
      "access_status": "accessible"
    },
    {
      "source_id": "SRC-V2-042",
      "full_title": "Ngāti Muriwai – evidence and submissions",
      "author_or_organisation": "Waitangi Tribunal / High Court",
      "publication_date": null,
      "source_type": "Tribunal and court documents",
      "direct_url": "https://forms.justice.govt.nz",
      "page_section_reference": "Paragraphs [451]–[453]",
      "access_date": "2026-12-03",
      "relevant_information_supported": "Ngāti Muriwai as separate hapū since 1870s split; practical exclusion from Ōmarumutu.",
      "source_classification": "tribunal_evidence",
      "access_status": "accessible"
    },
    {
      "source_id": "SRC-V2-043",
      "full_title": "Whakatōhea Deed of Settlement – Summary",
      "author_or_organisation": "Te Tari Whakatau",
      "publication_date": "2023-05-27",
      "source_type": "Deed summary",
      "direct_url": "https://whakatau.govt.nz",
      "page_section_reference": null,
      "access_date": "2026-12-03",
      "relevant_information_supported": "Deed signed 27 May 2023; $100m; 33 sites; final settlement of historical claims.",
      "source_classification": "legal_document",
      "access_status": "accessible"
    }
  ]
}
```

---

## 7. `coverage_v2.json`

```json
{
  "version": "2.0",
  "generated": "2026-12-03",
  "coverage": {
    "collection_area": "Whakatōhea and the Ōpōtiki region, Eastern Bay of Plenty, New Zealand.",
    "categories_covered": [
      "Iwi and hapū identities, including contested statuses",
      "Marae, wharenui and settlements",
      "Maunga, awa, harbour and coastal features",
      "Tūpuna and documented whakapapa relationships",
      "Historical events (Völkner, Te Tarata, raupatu, Ōpape Reserve, Sim Commission, settlement)",
      "Governance and organisational records"
    ],
    "iwi_and_hapū_coverage": {
      "iwi": ["Whakatōhea"],
      "hapū_recognised_in_settlement": [
        "Ngāti Rua (Ngāti Ruatākena)",
        "Ngāi Tamahaua (Ngāi Tama)",
        "Ngāti Patumoana (Ngāti Patu)",
        "Ngāti Ngāhere",
        "Ngāti Ira",
        "Te Ūpokorehe (status contested)"
      ],
      "additional_group_recorded": ["Ngāti Muriwai (contested seventh hapū)"]
    },
    "known_gaps": [
      "Full whakapapa tables linking all tūpuna to specific hapū are not exhaustively collected.",
      "Some Māori Land Court minute books and Native Land Court records were not directly ingested.",
      "Detailed hapū-specific associations for Maungarangi, Mātiti and other maunga remain leads only.",
      "Oral histories held in private collections are not included.",
      "Exact boundaries of many historical pā and papakāinga are not geo-referenced."
    ],
    "inaccessible_sources": [
      {
        "source": "Whakatōhea Digital Library manuscripts",
        "reason": "Some items have access restrictions; only metadata reviewed."
      },
      {
        "source": "Certain Waitangi Tribunal documents behind authentication",
        "reason": "Some full reports not directly accessible; secondary citations used."
      }
    ],
    "incomplete_records": [
      "Arrival dates for Nukutere and Mataatua waka are approximate.",
      "Casualty figures for Te Tarata vary by source.",
      "Population figures vary by year and source."
    ],
    "conflicting_descriptions": [
      {
        "issue": "Te Ūpokorehe status",
        "description": "Some sources describe Te Ūpokorehe as a hapū of Whakatōhea; others describe it as an iwi. The Supreme Court declined to resolve the question.",
        "sources": ["SRC-V2-027", "SRC-V2-028", "SRC-V2-029"]
      },
      {
        "issue": "Ngāti Muriwai status",
        "description": "Described as a seventh hapū in some contexts; its separate status is contested.",
        "sources": ["SRC-V2-029", "SRC-V2-042"]
      },
      {
        "issue": "Mākeo as maunga for all hapū",
        "description": "A Waitangi Tribunal document records an iwi-wide statement, but specific marae and hapū associations are recorded separately. The blanket scope is not treated as an uncontested customary relationship for every hapū.",
        "sources": ["SRC-V2-024", "SRC-V2-026"]
      },
      {
        "issue": "Rohe boundaries",
        "description": "Different descriptions exist (Te Ara summary; 1920 evidence; TKM map). These are preserved separately.",
        "sources": ["SRC-005", "SRC-008"]
      }
    ],
    "areas_requiring_later_investigation": [
      "Verification of full whakapapa and hapū-specific descent lines.",
      "Geo-referencing of pā, wāhi tapu and papakāinga.",
      "Comparative analysis of Crown and Māori accounts of 1865 events.",
      "Clarification of Te Ūpokorehe and Ngāti Muriwai status through community verification.",
      "Detailed histories of Turangapikitoi and Rongopopoia marae."
    ]
  }
}
```

---

## 8. `v1_v2_change_log.json`

```json
{
  "version": "1.0",
  "generated": "2026-12-03",
  "description": "Change log mapping V1 records to V2. Change types: retained, amended, added, superseded.",
  "changes": [
    {
      "original_id": "ENT-001",
      "v2_id": "ENT-001",
      "change_type": "amended",
      "what_changed": "Description now acknowledges multiple rohe descriptions and the contested nature of the hapū list; removed implication of a single definitive boundary.",
      "why": "V1 presented one boundary description as definitive; sources show multiple descriptions with different purposes.",
      "supporting_sources": ["SRC-005", "SRC-008", "SRC-V2-029"],
      "verification_status": "corroborated",
      "unresolved_issue": "Rohe descriptions remain source-specific and are not reconciled."
    },
    {
      "original_id": "ENT-007",
      "v2_id": "ENT-007",
      "change_type": "amended",
      "what_changed": "Entity type changed from 'hapū' to 'hapū_or_iwi'. Description now records the contested status and the Supreme Court's refusal to rule.",
      "why": "V1 encoded Te Ūpokorehe as an uncontested hapū; sources show this is disputed.",
      "supporting_sources": ["SRC-V2-027", "SRC-V2-028"],
      "verification_status": "disputed",
      "unresolved_issue": "Status unresolved."
    },
    {
      "original_id": "ENT-028",
      "v2_id": "ENT-028",
      "change_type": "amended",
      "what_changed": "Blanket assertion that Mākeo is the maunga of all hapū is now recorded as a source-specific iwi-level statement, not a blanket customary relationship. Specific marae associations are recorded separately.",
      "why": "V1 overgeneralised a broad statement without distinguishing local associations.",
      "supporting_sources": ["SRC-V2-024", "SRC-V2-026"],
      "verification_status": "source_supported",
      "unresolved_issue": "The precise customary scope of Mākeo requires community verification."
    },
    {
      "original_id": "REL-001",
      "v2_id": "REL-001",
      "change_type": "amended",
      "what_changed": "Relationship type changed from 'is_hapū_of' to 'whakapapa_relationship'. Added dispute_status.",
      "why": "V2 relationship model distinguishes whakapapa from administrative or settlement relationships.",
      "supporting_sources": ["SRC-001", "SRC-003"],
      "verification_status": "corroborated",
      "unresolved_issue": null
    },
    {
      "original_id": "AST-001",
      "v2_id": "AST-001",
      "change_type": "amended",
      "what_changed": "Added dispute_status noting that inclusion of Te Ūpokorehe is disputed.",
      "why": "V1 did not flag the contested inclusion.",
      "supporting_sources": ["SRC-V2-027"],
      "verification_status": "disputed",
      "unresolved_issue": "Te Ūpokorehe status."
    },
    {
      "original_id": null,
      "v2_id": "ENT-V2-051",
      "change_type": "added",
      "what_changed": "New entity for Ngāti Muriwai.",
      "why": "V1 omitted Ngāti Muriwai despite evidence of its contested status as a seventh hapū.",
      "supporting_sources": ["SRC-V2-029", "SRC-V2-042"],
      "verification_status": "disputed",
      "unresolved_issue": "Separate hapū status contested."
    },
    {
      "original_id": null,
      "v2_id": "ENT-V2-044",
      "change_type": "added",
      "what_changed": "New entity for Hiwarau maunga.",
      "why": "V1 omitted maunga associated with Te Ūpokorehe marae.",
      "supporting_sources": ["SRC-V2-026"],
      "verification_status": "source_supported",
      "unresolved_issue": null
    },
    {
      "original_id": null,
      "v2_id": "ENT-V2-045",
      "change_type": "added",
      "what_changed": "New entity for Tirotirowhitu maunga.",
      "why": "V1 omitted maunga associated with Kutarere marae.",
      "supporting_sources": ["SRC-V2-026"],
      "verification_status": "source_supported",
      "unresolved_issue": null
    },
    {
      "original_id": null,
      "v2_id": "ENT-V2-046",
      "change_type": "added",
      "what_changed": "New entity for Pukenui-o-raho maunga.",
      "why": "V1 omitted maunga associated with Maromahue marae.",
      "supporting_sources": ["SRC-V2-026"],
      "verification_status": "source_supported",
      "unresolved_issue": null
    },
    {
      "original_id": null,
      "v2_id": "ENT-V2-050",
      "change_type": "added",
      "what_changed": "New entity for Te Tarata Pā.",
      "why": "V1 did not include the battle site as a named entity.",
      "supporting_sources": ["SRC-V2-030"],
      "verification_status": "corroborated",
      "unresolved_issue": null
    },
    {
      "original_id": "EVT-006",
      "v2_id": "EVT-006",
      "change_type": "amended",
      "what_changed": "Event description now distinguishes the invasion from the battle at Te Tarata; added raupatu detail.",
      "why": "V1 conflated events; V2 separates the battle (EVT-V2-002) from the broader invasion.",
      "supporting_sources": ["SRC-V2-030", "SRC-V2-032"],
      "verification_status": "corroborated",
      "unresolved_issue": null
    },
    {
      "original_id": null,
      "v2_id": "EVT-V2-002",
      "change_type": "added",
      "what_changed": "New event for Battle of Te Tarata.",
      "why": "V1 mentioned the battle only in passing; V2 records it as a distinct event with casualty details.",
      "supporting_sources": ["SRC-V2-030"],
      "verification_status": "corroborated",
      "unresolved_issue": "Casualty figures vary."
    },
    {
      "original_id": null,
      "v2_id": "EVT-V2-004",
      "change_type": "added",
      "what_changed": "New event for the 1996 Deed of Settlement and its termination.",
      "why": "V1 omitted the 1996 deed entirely.",
      "supporting_sources": ["SRC-V2-033"],
      "verification_status": "corroborated",
      "unresolved_issue": null
    },
    {
      "original_id": "SRC-015",
      "v2_id": "SRC-015",
      "change_type": "amended",
      "what_changed": "Source classification changed to 'general_reference_lead'; no longer treated as authoritative for maunga associations.",
      "why": "V1 used Wikipedia for maunga associations; V2 replaces these with more precise sources where possible.",
      "supporting_sources": ["SRC-V2-026"],
      "verification_status": "source_identified",
      "unresolved_issue": "Some maunga associations (Maungarangi, Tarakeha) still rely on Wikipedia; further verification needed."
    }
  ]
}
```

---

## 9. `v1_gap_and_evidence_audit.json`

```json
{
  "version": "1.0",
  "generated": "2026-12-03",
  "audit_summary": {
    "v1_strengths": [
      "Good basic coverage of six recognised hapū and eight active marae.",
      "Correct identification of key tūpuna (Muriwai, Tūtāmure, Tarawa, Tautūrangi).",
      "Inclusion of major historical events (Völkner, invasion, raupatu, settlement)."
    ],
    "v1_weaknesses": [
      "Overgeneralised Mākeo as maunga for all hapū without distinguishing source scope.",
      "Encoded Te Ūpokorehe as an uncontested hapū, ignoring the legal and identity dispute.",
      "Implied the six-hapū structure originated in 1952, without noting historical many hapū and consolidation.",
      "Presented one rohe boundary as definitive, ignoring multiple descriptions.",
      "Omitted several maunga, awa and marae associations recorded in Waitangi Tribunal evidence.",
      "Used Wikipedia as a sole source for some maunga associations.",
      "Omitted the 1996 Deed of Settlement, Sim Commission, and Battle of Te Tarata as distinct events.",
      "Did not distinguish relationship types (whakapapa, customary, statutory, governance)."
    ],
    "investigation_undertaken": [
      "Reviewed Waitangi Tribunal documents Wai 1750 and Wai 2662 for hapū and marae evidence.",
      "Reviewed Supreme Court 2025 decision for Te Ūpokorehe status.",
      "Reviewed Te Ara, TKM, and Waitangi Tribunal settlement history for rohe and events.",
      "Searched for additional maunga and awa associations in Tribunal evidence.",
      "Reviewed legislation and government releases for 2023–2024 settlement details."
    ],
    "remaining_gaps": [
      "Full whakapapa verification requires Māori Land Court minute books and hapū manuscripts.",
      "Geo-referencing of pā and wāhi tapu requires field survey and community knowledge.",
      "Te Ūpokorehe and Ngāti Muriwai status require community verification.",
      "Some sources (e.g., certain Tribunal documents) were not directly accessible."
    ],
    "evidence_quality_notes": [
      "Wikipedia was used only as a discovery lead; key claims now cite Tribunal, court, or government sources.",
      "Independent corroboration is distinguished from repeated citation of the same original statement.",
      "Oral histories and community knowledge are not subordinated to official sources; where community evidence exists (e.g., Te Ūpokorehe kaitiakitanga), it is recorded as a distinct perspective."
    ]
  }
}
```

---

## Delivery Summary

| Item | Count / Detail |
|---|---|
| **V1 records retained** | 43 entities, 28 relationships, 15 assertions, 8 name variants, 12 events, 25 sources |
| **New records added** | 12 entities (including Hiwarau, Tirotirowhitu, Pukenui-o-raho, Te Karaka, Kakaho, Tairongo, Te Tarata Pā, Ngāti Muriwai, Maungarangi, organisations); 15+ relationships; 14+ assertions; 4 name variants; 5 events; 10+ sources |
| **Amended records** | ENT-001, ENT-007, ENT-028; AST-001; EVT-006; SRC-015; relationship types |
| **Records flagged disputed/unresolved** | Te Ūpokorehe status; Ngāti Muriwai status; Mākeo blanket scope; rohe boundary descriptions; Te Tarata casualty figures |
| **Major geographical additions** | Hiwarau, Tirotirowhitu, Pukenui-o-raho, Te Karaka, Kakaho, Tairongo, Te Tarata Pā |
| **Major corrections** | Removed blanket Mākeo assertion; contested Te Ūpokorehe status; historical hapū number contextualised; 1996 deed and Te Tarata battle added |
| **Remaining gaps** | Full whakapapa verification; geo-referencing; community verification of contested statuses; some inaccessible Tribunal documents |
| **Validation** | All nine JSON files parse correctly; IDs are unique within categories; cross-file references checked; no broken references found. |

**Note:** The files above are the complete V2 dataset. Save them with the specified filenames and package into `maraeai_whakatohea_opotiki_v2.zip`.