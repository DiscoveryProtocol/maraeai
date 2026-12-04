# V3 Data Patch — Whakatōhea source reconciliation

This is a reviewable, additive patch specification for `researchv3.md`. Apply it to the V3 data blocks when the dataset is next consolidated. It preserves existing V1/V2 material and does not claim unresolved whakapapa as fact.

## Scope and handling

- Adds direct Māori Maps references for the eight marae already represented in V3.
- Records the locally supplied Roimata wharekai spelling **Umu Tao Noa a Tairongo**; retain Māori Maps’ displayed “Te Umutao Noa a Tairongo” as a source spelling, not as a reason to overwrite the local form.
- Treats **Ngāti Patu** as a locally used short form for **Ngāti Patumoana** only within this Whakatōhea dataset. It is not a globally unique hapū name. Do not merge it with the separate Hauraki Ngāti Patu affiliated with Ngāti Maru.
- Adds Te Pahi as a distinct pā/site record at the Waiaua River–Te Māpara stream confluence, attributed to the Treaty settlement documents.
- Keeps source spellings and discrepancies visible; does not infer that similarly named places, streams, marae, or tūpuna are identical.
- Leaves Te Ara/Te Wehi whakapapa chart lines out of the normalized assertions until their identities and source-level citations have been checked.

## Source records to add

| ID | Source | URL | Supports |
|---|---|---|---|
| SRC-V3-044 | Māori Maps — Ōmarumutu Marae | https://maorimaps.com/marae/%C5%8Dmarumutu | Direct marae profile |
| SRC-V3-045 | Māori Maps — Ōpape Marae | https://maorimaps.com/marae/opape | Direct marae profile |
| SRC-V3-046 | Māori Maps — Waiaua Marae | https://maorimaps.com/mi/marae/waiaua | Direct marae, hapū, wharenui, wharekai, maunga and awa profile |
| SRC-V3-047 | Māori Maps — Terere Marae | https://maorimaps.com/mi/marae/terere | Direct marae and associated names/profile |
| SRC-V3-048 | Māori Maps — Ōpeke Marae | https://www.maorimaps.com/marae/%C5%8Dpeke | Direct marae, associated names and alternate profile names |
| SRC-V3-049 | Māori Maps — Roimata Marae | https://maorimaps.com/marae/roimata | Direct marae, wharekai, maunga and awa profile |
| SRC-V3-050 | Māori Maps — Kutarere Marae | https://maorimaps.com/marae/kutarere | Direct marae, wharenui, maunga and awa profile |
| SRC-V3-051 | Māori Maps — Maromahue Marae | https://maorimaps.com/marae/maromahue | Direct marae, wharenui, maunga and awa profile |
| SRC-V3-052 | Whakatohea settlement documents schedule, p. 9 | https://whakatau.govt.nz/assets/Treaty-Settlements/FIND_Treaty_Settlements/Whakatohea/DOS_documents/Whakatohea-Documents-Schedule-27-May-2023.pdf#page=9 | Te Pahi fortified pā and its location at the Waiaua–Te Māpara confluence |
| SRC-V3-053 | Te Ara — Nukutere waka whakapapa chart | https://teara.govt.nz/en/whakapapa/3683/nukutere-canoe-genealogical-charts | Chart source for future whakapapa reconciliation; not an identity assertion by itself |
| SRC-V3-054 | Te Ara — Mataatua waka whakapapa chart | https://teara.govt.nz/en/whakapapa/382/mataatua-waka-genealogical-chart | Chart source for future whakapapa reconciliation; not an identity assertion by itself |
| SRC-V3-055 | Te Wehi o Te Rangi — Whakatōhea whakapapa chart | https://tewehioterangi.com/whakatohea.html | Secondary compilation/chart; use with its cited historical sources and do not treat as sole proof |
| SRC-V3-056 | Local knowledge supplied in this review | — | Locally supplied spelling “Umu Tao Noa a Tairongo”; locally explained short-form usage and distinction between same-named hapū |

## Data changes

| Existing V3 record | Change |
|---|---|
| Ōmarumutu Marae | Add SRC-V3-044 as a direct profile source. Keep the recorded connection to Mākeo and Waiaua attributed to its evidence. Wharenui: Tūtāmure; wharekai: Hine-i-kauia, where supported by the profile/source record. |
| Ōpape Marae | Add SRC-V3-045. Keep the profile’s Ngāi Tamahaua/Ngāi Tama, Muriwai, Tapairu, Tarakeha and Opepe associations as source-attributed fields; do not collapse variant spellings silently. |
| Waiaua Marae | Add SRC-V3-046. Preserve Ngāti Patumoana as the full hapū name; record Ngāti Patu as a locally used short form with locality scope. Wharenui: Ruamoko; wharekai: Te Puritanga; maunga: Mākeo; awa: Waiaua. The profile states the wharenui opened in 1899; replace the weaker Wikipedia-only citation for that fact with this direct profile. |
| Terere Marae | Add SRC-V3-047. Preserve the user-confirmed equivalence of “Terere” and “Te Rere” as spelling/name variants for the same marae, located on Te Rere Road. Keep profile associations (including Ngāti Ngāhere, Te Iringa, Whiripare, Maungarangi, Ōtara and Pakihi) source-attributed. |
| Ōpeke Marae | Add SRC-V3-048. Preserve Ōpekerau, Waioeka and Waioweka as profile-reported alternate names. Keep Ngāti Īrapuaia/Ngāti Ira and associated names as profile-attributed; do not infer equivalence among similarly named people or places. |
| Roimata Marae | Add SRC-V3-049. Set the locally supplied wharekai display spelling to **Umu Tao Noa a Tairongo**. Store “Te Umutao Noa a Tairongo” as the Māori Maps source spelling. Preserve Te Ao Marama, Hiwarau, Te Karaka and Tairongo with their appropriate profile roles. |
| Kutarere Marae | Add SRC-V3-050. Record Te Poho o Tamaterangi, Ani-i-waho and Tirotirowhitu as profile names/associations, and Kutarere as the profile’s awa. Keep Kakaho as a separate stream record from its existing broad Ōhiwa source; do not alias it to Kutarere awa. |
| Maromahue Marae | Add SRC-V3-051. Preserve both profile forms “Kahungunui” (prose) and “Kahungunu” (key information) as source spellings pending local review; record Pouwharekura, Pukenui-o-raho and Waiotahe/Waiotahi with source-attributed roles. |
| Hapū name variant NV-003 “Ngāti Patu” | Change its relationship from unqualified abbreviation to a locality-scoped short-form/alternative-name assertion for Ngāti Patumoana in the Whakatōhea/Waiaua Marae context. Add a disambiguation note: same name occurs elsewhere, including Hauraki; do not conflate identities or affiliations. |
| New pā/site: Te Pahi | Add a distinct fortified pā/site entity for Te Pahi, attributed to SRC-V3-052 and described as associated with Ngāti Ngāhere at the Waiaua River–Te Māpara stream confluence. Do not merge it with Waiaua Marae or infer that it is the candidate pā Mākeo. |
| New place: Te Māpara stream | Add a separate stream/place entity only if the V3 schema needs an entity to represent the confluence stated in SRC-V3-052. Link it to Te Pahi as a location relation, not as a marae awa affiliation. |

## Validation corrections

The existing V3 coverage summary reports counts that do not match the arrays it describes (relationships, assertions, events and sources). Recompute every count from the final JSON arrays when this patch is merged; do not copy forward the stale totals. Re-run the existing referential-integrity checks after assigning final IDs. This patch specification intentionally does not guess those final totals.

The source list above records evidence and intended changes; it does not independently validate every genealogical relationship in the three charts. Keep chart-derived relationships pending source-by-source reconciliation and local review.


## Machine-readable companion

The corresponding structured patch records are in [`researchv3_addendum.json`](researchv3_addendum.json). It contains source records, the Te Pahi and Roimata wharekai entities, their relationship, direct source additions for the eight existing marae, and the locality-scoped Ngāti Patu name correction. Merge it with the matching V3 arrays and apply its source/variant updates; then recompute coverage counts and validation results.
