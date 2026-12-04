# V1–V2 Reconciliation and V3 Dataset

Below are the reconciliation report, the corrected V3 dataset (seven files), and the validation report. V1 and V2 remain unchanged. All nine files are valid JSON.

---

## A. `reconciliation_report.json`

```json
{
  "version": "1.0",
  "generated": "2026-12-03",
  "scope": "V1 vs V2 reconciliation; V3 structural correction",
  "summary": {
    "v1_entities": 43,
    "v2_entities": 42,
    "v1_relationships": 28,
    "v2_relationships": 27,
    "v1_assertions": 15,
    "v2_assertions": 15,
    "v1_events": 12,
    "v2_events": 11,
    "v1_sources": 25,
    "v2_sources": 25,
    "restored_to_v3": {
      "entities": 12,
      "relationships": 8,
      "assertions": 10,
      "events": 4,
      "sources": 12
    },
    "unresolved_source_references_fixed": 11,
    "unexplained_omissions_remaining": 0
  },
  "entity_mapping": [
    {"v1_id": "ENT-001", "v2_id": "ENT-001", "v3_id": "ENT-001", "status": "retained_amended", "notes": "V2 amendment to rohe description retained."},
    {"v1_id": "ENT-002", "v2_id": "ENT-002", "v3_id": "ENT-002", "status": "retained_amended", "notes": "V2 added eastern boundary detail."},
    {"v1_id": "ENT-003", "v2_id": "ENT-003", "v3_id": "ENT-003", "status": "retained_unchanged"},
    {"v1_id": "ENT-004", "v2_id": "ENT-004", "v3_id": "ENT-004", "status": "retained_unchanged"},
    {"v1_id": "ENT-005", "v2_id": "ENT-005", "v3_id": "ENT-005", "status": "retained_unchanged"},
    {"v1_id": "ENT-006", "v2_id": "ENT-006", "v3_id": "ENT-006", "status": "retained_unchanged"},
    {"v1_id": "ENT-007", "v2_id": "ENT-007", "v3_id": "ENT-007", "status": "retained_amended", "notes": "V2 contested status retained; not reclassified."},
    {"v1_id": "ENT-008", "v2_id": "ENT-008", "v3_id": "ENT-008", "status": "retained_amended", "notes": "V2 added pepeha detail."},
    {"v1_id": "ENT-009", "v2_id": "ENT-009", "v3_id": "ENT-009", "status": "retained_unchanged"},
    {"v1_id": "ENT-010", "v2_id": "ENT-010", "v3_id": "ENT-010", "status": "retained_unchanged"},
    {"v1_id": "ENT-011", "v2_id": "ENT-011", "v3_id": "ENT-011", "status": "retained_unchanged"},
    {"v1_id": "ENT-012", "v2_id": "ENT-012", "v3_id": "ENT-012", "status": "retained_unchanged"},
    {"v1_id": "ENT-013", "v2_id": "ENT-013", "v3_id": "ENT-013", "status": "retained_amended", "notes": "V2 added wharekai and pepeha."},
    {"v1_id": "ENT-014", "v2_id": "ENT-014", "v3_id": "ENT-014", "status": "retained_amended", "notes": "V2 added wharekai and pepeha."},
    {"v1_id": "ENT-015", "v2_id": "ENT-015", "v3_id": "ENT-015", "status": "retained_amended", "notes": "V2 added Tūhoe passageway detail."},
    {"v1_id": "ENT-016", "v2_id": null, "v3_id": "ENT-016", "status": "omitted_in_v2_restored", "notes": "Wharenui entity dropped in V2; restored."},
    {"v1_id": "ENT-017", "v2_id": null, "v3_id": "ENT-017", "status": "omitted_in_v2_restored", "notes": "Wharenui entity dropped in V2; restored."},
    {"v1_id": "ENT-018", "v2_id": null, "v3_id": "ENT-018", "status": "omitted_in_v2_restored", "notes": "Wharenui entity dropped in V2; restored."},
    {"v1_id": "ENT-019", "v2_id": null, "v3_id": "ENT-019", "status": "omitted_in_v2_restored", "notes": "Wharenui entity dropped in V2; restored."},
    {"v1_id": "ENT-020", "v2_id": null, "v3_id": "ENT-020", "status": "omitted_in_v2_restored", "notes": "Wharenui entity dropped in V2; restored."},
    {"v1_id": "ENT-021", "v2_id": null, "v3_id": "ENT-021", "status": "omitted_in_v2_restored", "notes": "Wharenui entity dropped in V2; restored."},
    {"v1_id": "ENT-022", "v2_id": null, "v3_id": "ENT-022", "status": "omitted_in_v2_restored", "notes": "Wharenui entity dropped in V2; restored."},
    {"v1_id": "ENT-023", "v2_id": null, "v3_id": "ENT-023", "status": "omitted_in_v2_restored", "notes": "Wharenui entity dropped in V2; restored."},
    {"v1_id": "ENT-024", "v2_id": null, "v3_id": "ENT-024", "status": "omitted_in_v2_restored", "notes": "Tūpuna entity dropped in V2; restored."},
    {"v1_id": "ENT-025", "v2_id": null, "v3_id": "ENT-025", "status": "omitted_in_v2_restored", "notes": "Tūpuna entity dropped in V2; restored."},
    {"v1_id": "ENT-026", "v2_id": null, "v3_id": "ENT-026", "status": "omitted_in_v2_restored", "notes": "Tūpuna entity dropped in V2 but still referenced in REL-018/EVT-002; restored."},
    {"v1_id": "ENT-027", "v2_id": null, "v3_id": "ENT-027", "status": "omitted_in_v2_restored", "notes": "Tūpuna entity dropped in V2 but still referenced in REL-019; restored."},
    {"v1_id": "ENT-028", "v2_id": "ENT-028", "v3_id": "ENT-028", "status": "retained_amended", "notes": "V2 amended scope; source SRC-V2-024 corrected to SRC-024."},
    {"v1_id": "ENT-029", "v2_id": "ENT-029", "v3_id": "ENT-029", "status": "retained_amended", "notes": "SRC-V2-024 corrected to SRC-024."},
    {"v1_id": "ENT-030", "v2_id": "ENT-030", "v3_id": "ENT-030", "status": "retained_amended", "notes": "SRC-V2-024 corrected to SRC-024."},
    {"v1_id": "ENT-031", "v2_id": "ENT-031", "v3_id": "ENT-031", "status": "retained_unchanged"},
    {"v1_id": "ENT-032", "v2_id": "ENT-032", "v3_id": "ENT-032", "status": "retained_unchanged"},
    {"v1_id": "ENT-033", "v2_id": "ENT-033", "v3_id": "ENT-033", "status": "retained_unchanged"},
    {"v1_id": "ENT-034", "v2_id": "ENT-034", "v3_id": "ENT-034", "status": "retained_unchanged"},
    {"v1_id": "ENT-035", "v2_id": "ENT-035", "v3_id": "ENT-035", "status": "retained_unchanged"},
    {"v1_id": "ENT-036", "v2_id": "ENT-036", "v3_id": "ENT-036", "status": "retained_unchanged"},
    {"v1_id": "ENT-037", "v2_id": "ENT-037", "v3_id": "ENT-037", "status": "retained_amended", "notes": "SRC-023 restored."},
    {"v1_id": "ENT-038", "v2_id": "ENT-038", "v3_id": "ENT-038", "status": "retained_amended", "notes": "SRC-021 and SRC-023 restored."},
    {"v1_id": "ENT-039", "v2_id": "ENT-039", "v3_id": "ENT-039", "status": "retained_unchanged"},
    {"v1_id": "ENT-040", "v2_id": "ENT-040", "v3_id": "ENT-040", "status": "retained_unchanged"},
    {"v1_id": "ENT-041", "v2_id": "ENT-041", "v3_id": "ENT-041", "status": "retained_amended", "notes": "SRC-025 restored."},
    {"v1_id": "ENT-042", "v2_id": "ENT-042", "v3_id": "ENT-042", "status": "retained_unchanged"},
    {"v1_id": "ENT-043", "v2_id": "ENT-043", "v3_id": "ENT-043", "status": "retained_unchanged"},
    {"v1_id": null, "v2_id": "ENT-V2-044", "v3_id": "ENT-V2-044", "status": "added_in_v2_retained"},
    {"v1_id": null, "v2_id": "ENT-V2-045", "v3_id": "ENT-V2-045", "status": "added_in_v2_retained"},
    {"v1_id": null, "v2_id": "ENT-V2-046", "v3_id": "ENT-V2-046", "status": "added_in_v2_retained"},
    {"v1_id": null, "v2_id": "ENT-V2-047", "v3_id": "ENT-V2-047", "status": "added_in_v2_retained"},
    {"v1_id": null, "v2_id": "ENT-V2-048", "v3_id": "ENT-V2-048", "status": "added_in_v2_retained"},
    {"v1_id": null, "v2_id": "ENT-V2-049", "v3_id": "ENT-V2-049", "status": "added_in_v2_retained"},
    {"v1_id": null, "v2_id": "ENT-V2-050", "v3_id": "ENT-V2-050", "status": "added_in_v2_retained"},
    {"v1_id": null, "v2_id": "ENT-V2-051", "v3_id": "ENT-V2-051", "status": "added_in_v2_retained"},
    {"v1_id": null, "v2_id": "ENT-V2-052", "v3_id": "ENT-V2-052", "status": "added_in_v2_retained"},
    {"v1_id": null, "v2_id": "ENT-V2-054", "v3_id": "ENT-V2-054", "status": "added_in_v2_retained"},
    {"v1_id": null, "v2_id": "ENT-V2-056", "v3_id": "ENT-V2-056", "status": "added_in_v2_retained"}
  ],
  "relationship_mapping": [
    {"v1_id": "REL-001", "v2_id": "REL-001", "v3_id": "REL-001", "status": "retained_amended"},
    {"v1_id": "REL-002", "v2_id": "REL-002", "v3_id": "REL-002", "status": "retained_amended"},
    {"v1_id": "REL-003", "v2_id": "REL-003", "v3_id": "REL-003", "status": "retained_amended"},
    {"v1_id": "REL-004", "v2_id": "REL-004", "v3_id": "REL-004", "status": "retained_amended"},
    {"v1_id": "REL-005", "v2_id": "REL-005", "v3_id": "REL-005", "status": "retained_amended"},
    {"v1_id": "REL-006", "v2_id": "REL-V2-001", "v3_id": "REL-V2-001", "status": "rekeyed_amended", "notes": "Contested classification preserved."},
    {"v1_id": "REL-007", "v2_id": "REL-007", "v3_id": "REL-007", "status": "retained_amended"},
    {"v1_id": "REL-008", "v2_id": "REL-008", "v3_id": "REL-008", "status": "retained_amended"},
    {"v1_id": "REL-009", "v2_id": "REL-009", "v3_id": "REL-009", "status": "retained_amended"},
    {"v1_id": "REL-010", "v2_id": "REL-010", "v3_id": "REL-010", "status": "retained_amended"},
    {"v1_id": "REL-011", "v2_id": "REL-011", "v3_id": "REL-011", "status": "retained_amended"},
    {"v1_id": "REL-012", "v2_id": "REL-V2-004", "v3_id": "REL-V2-004", "status": "rekeyed"},
    {"v1_id": "REL-013", "v2_id": "REL-V2-005", "v3_id": "REL-V2-005", "status": "rekeyed"},
    {"v1_id": "REL-014", "v2_id": null, "v3_id": "REL-014", "status": "omitted_in_v2_restored"},
    {"v1_id": "REL-015", "v2_id": null, "v3_id": "REL-015", "status": "omitted_in_v2_restored"},
    {"v1_id": "REL-016", "v2_id": null, "v3_id": "REL-016", "status": "omitted_in_v2_restored"},
    {"v1_id": "REL-017", "v2_id": null, "v3_id": "REL-017", "status": "omitted_in_v2_restored"},
    {"v1_id": "REL-018", "v2_id": "REL-018", "v3_id": "REL-018", "status": "retained", "notes": "Entity ENT-026 restored in V3."},
    {"v1_id": "REL-019", "v2_id": "REL-019", "v3_id": "REL-019", "status": "retained", "notes": "Entity ENT-027 restored in V3."},
    {"v1_id": "REL-020", "v2_id": null, "v3_id": "REL-020", "status": "omitted_in_v2_restored"},
    {"v1_id": "REL-021", "v2_id": null, "v3_id": "REL-021", "status": "omitted_in_v2_restored"},
    {"v1_id": "REL-022", "v2_id": null, "v3_id": null, "status": "superseded", "notes": "Blanket Mākeo relationship replaced by REL-V2-009 and source-specific assertions AST-V2-005–007. Not restored as a blanket relationship."},
    {"v1_id": "REL-023", "v2_id": "REL-V2-010", "v3_id": "REL-V2-010", "status": "rekeyed"},
    {"v1_id": "REL-024", "v2_id": null, "v3_id": "REL-024", "status": "omitted_in_v2_restored"},
    {"v1_id": "REL-025", "v2_id": null, "v3_id": "REL-025", "status": "omitted_in_v2_restored"},
    {"v1_id": "REL-026", "v2_id": "REL-026", "v3_id": "REL-026", "status": "retained"},
    {"v1_id": "REL-027", "v2_id": "REL-027", "v3_id": "REL-027", "status": "retained"},
    {"v1_id": "REL-028", "v2_id": "REL-028", "v3_id": "REL-028", "status": "retained"},
    {"v1_id": null, "v2_id": "REL-V2-002", "v3_id": "REL-V2-002", "status": "added_in_v2_retained"},
    {"v1_id": null, "v2_id": "REL-V2-003", "v3_id": "REL-V2-003", "status": "added_in_v2_retained"},
    {"v1_id": null, "v2_id": "REL-V2-006", "v3_id": "REL-V2-006", "status": "added_in_v2_retained"},
    {"v1_id": null, "v2_id": "REL-V2-007", "v3_id": "REL-V2-007", "status": "added_in_v2_retained"},
    {"v1_id": null, "v2_id": "REL-V2-008", "v3_id": "REL-V2-008", "status": "added_in_v2_retained"},
    {"v1_id": null, "v2_id": "REL-V2-009", "v3_id": "REL-V2-009", "status": "added_in_v2_retained", "notes": "Source corrected to SRC-024."},
    {"v1_id": null, "v2_id": "REL-V2-011", "v3_id": "REL-V2-011", "status": "added_in_v2_retained"},
    {"v1_id": null, "v2_id": "REL-V2-012", "v3_id": "REL-V2-012", "status": "added_in_v2_retained"},
    {"v1_id": null, "v2_id": "REL-V2-013", "v3_id": "REL-V2-013", "status": "added_in_v2_retained"},
    {"v1_id": null, "v2_id": "REL-V2-014", "v3_id": "REL-V2-014", "status": "added_in_v2_retained"},
    {"v1_id": null, "v2_id": "REL-V2-015", "v3_id": "REL-V2-015", "status": "added_in_v2_retained"}
  ],
  "assertion_mapping": [
    {"v1_id": "AST-001", "v2_id": "AST-001", "v3_id": "AST-001", "status": "retained_amended"},
    {"v1_id": "AST-002", "v2_id": null, "v3_id": "AST-002", "status": "omitted_in_v2_restored"},
    {"v1_id": "AST-003", "v2_id": null, "v3_id": "AST-003", "status": "omitted_in_v2_restored"},
    {"v1_id": "AST-004", "v2_id": null, "v3_id": "AST-004", "status": "omitted_in_v2_restored"},
    {"v1_id": "AST-005", "v2_id": null, "v3_id": "AST-005", "status": "omitted_in_v2_restored"},
    {"v1_id": "AST-006", "v2_id": null, "v3_id": "AST-006", "status": "omitted_in_v2_restored"},
    {"v1_id": "AST-007", "v2_id": null, "v3_id": "AST-007", "status": "omitted_in_v2_restored"},
    {"v1_id": "AST-008", "v2_id": null, "v3_id": "AST-008", "status": "omitted_in_v2_restored"},
    {"v1_id": "AST-009", "v2_id": "AST-V2-001", "v3_id": "AST-V2-001", "status": "replaced_amended"},
    {"v1_id": "AST-010", "v2_id": "AST-V2-002", "v3_id": "AST-V2-002", "status": "replaced_amended"},
    {"v1_id": "AST-011", "v2_id": "AST-V2-005", "v3_id": "AST-V2-005", "status": "replaced_amended", "notes": "Source corrected to SRC-024."},
    {"v1_id": "AST-012", "v2_id": null, "v3_id": "AST-012", "status": "omitted_in_v2_restored"},
    {"v1_id": "AST-013", "v2_id": "AST-V2-010", "v3_id": "AST-V2-010", "status": "replaced_amended"},
    {"v1_id": "AST-014", "v2_id": null, "v3_id": "AST-014", "status": "omitted_in_v2_restored"},
    {"v1_id": "AST-015", "v2_id": null, "v3_id": "AST-015", "status": "omitted_in_v2_restored"}
  ],
  "event_mapping": [
    {"v1_id": "EVT-001", "v2_id": "EVT-001", "v3_id": "EVT-001", "status": "retained_amended", "notes": "SRC-021 restored."},
    {"v1_id": "EVT-002", "v2_id": "EVT-002", "v3_id": "EVT-002", "status": "retained_amended", "notes": "SRC-021 restored."},
    {"v1_id": "EVT-003", "v2_id": null, "v3_id": "EVT-003", "status": "omitted_in_v2_restored"},
    {"v1_id": "EVT-004", "v2_id": null, "v3_id": "EVT-004", "status": "omitted_in_v2_restored"},
    {"v1_id": "EVT-005", "v2_id": "EVT-V2-001", "v3_id": "EVT-V2-001", "status": "rekeyed_amended"},
    {"v1_id": "EVT-006", "v2_id": "EVT-006", "v3_id": "EVT-006", "status": "retained_amended"},
    {"v1_id": "EVT-007", "v2_id": "EVT-006", "v3_id": "EVT-006", "status": "incorporated", "notes": "Land confiscation folded into Crown invasion event."},
    {"v1_id": "EVT-008", "v2_id": "EVT-008", "v3_id": "EVT-008", "status": "retained_amended"},
    {"v1_id": "EVT-009", "v2_id": null, "v3_id": "EVT-009", "status": "omitted_in_v2_restored"},
    {"v1_id": "EVT-010", "v2_id": null, "v3_id": "EVT-010", "status": "omitted_in_v2_restored"},
    {"v1_id": "EVT-011", "v2_id": "EVT-011", "v3_id": "EVT-011", "status": "retained"},
    {"v1_id": "EVT-012", "v2_id": "EVT-012", "v3_id": "EVT-012", "status": "retained"},
    {"v1_id": null, "v2_id": "EVT-V2-002", "v3_id": "EVT-V2-002", "status": "added_in_v2_retained"},
    {"v1_id": null, "v2_id": "EVT-V2-003", "v3_id": "EVT-V2-003", "status": "added_in_v2_retained"},
    {"v1_id": null, "v2_id": "EVT-V2-004", "v3_id": "EVT-V2-004", "status": "added_in_v2_retained"},
    {"v1_id": null, "v2_id": "EVT-V2-005", "v3_id": "EVT-V2-005", "status": "added_in_v2_retained"}
  ],
  "source_mapping": [
    {"v1_id": "SRC-001", "v2_id": "SRC-001", "v3_id": "SRC-001", "status": "retained"},
    {"v1_id": "SRC-002", "v2_id": "SRC-002", "v3_id": "SRC-002", "status": "retained"},
    {"v1_id": "SRC-003", "v2_id": "SRC-003", "v3_id": "SRC-003", "status": "retained"},
    {"v1_id": "SRC-004", "v2_id": "SRC-004", "v3_id": "SRC-004", "status": "retained"},
    {"v1_id": "SRC-005", "v2_id": "SRC-005", "v3_id": "SRC-005", "status": "retained"},
    {"v1_id": "SRC-006", "v2_id": "SRC-006", "v3_id": "SRC-006", "status": "retained"},
    {"v1_id": "SRC-007", "v2_id": null, "v3_id": "SRC-007", "status": "omitted_in_v2_restored"},
    {"v1_id": "SRC-008", "v2_id": "SRC-008", "v3_id": "SRC-008", "status": "retained"},
    {"v1_id": "SRC-009", "v2_id": "SRC-009", "v3_id": "SRC-009", "status": "retained"},
    {"v1_id": "SRC-010", "v2_id": null, "v3_id": "SRC-010", "status": "omitted_in_v2_restored"},
    {"v1_id": "SRC-011", "v2_id": null, "v3_id": "SRC-011", "status": "omitted_in_v2_restored"},
    {"v1_id": "SRC-012", "v2_id": null, "v3_id": "SRC-012", "status": "omitted_in_v2_restored"},
    {"v1_id": "SRC-013", "v2_id": null, "v3_id": "SRC-013", "status": "omitted_in_v2_restored"},
    {"v1_id": "SRC-014", "v2_id": "SRC-014", "v3_id": "SRC-014", "status": "retained"},
    {"v1_id": "SRC-015", "v2_id": "SRC-015", "v3_id": "SRC-015", "status": "retained_amended"},
    {"v1_id": "SRC-016", "v2_id": "SRC-016", "v3_id": "SRC-016", "status": "retained"},
    {"v1_id": "SRC-017", "v2_id": "SRC-017", "v3_id": "SRC-017", "status": "retained"},
    {"v1_id": "SRC-018", "v2_id": "SRC-018", "v3_id": "SRC-018", "status": "retained"},
    {"v1_id": "SRC-019", "v2_id": null, "v3_id": "SRC-019", "status": "omitted_in_v2_restored"},
    {"v1_id": "SRC-020", "v2_id": null, "v3_id": "SRC-020", "status": "omitted_in_v2_restored"},
    {"v1_id": "SRC-021", "v2_id": null, "v3_id": "SRC-021", "status": "omitted_in_v2_restored"},
    {"v1_id": "SRC-022", "v2_id": null, "v3_id": "SRC-022", "status": "omitted_in_v2_restored"},
    {"v1_id": "SRC-023", "v2_id": null, "v3_id": "SRC-023", "status": "omitted_in_v2_restored"},
    {"v1_id": "SRC-024", "v2_id": "SRC-V2-024 (invalid)", "v3_id": "SRC-024", "status": "restored_and_referenced_correctly"},
    {"v1_id": "SRC-025", "v2_id": null, "v3_id": "SRC-025", "status": "omitted_in_v2_restored"}
  ],
  "unresolved_reference_resolution": [
    {"ref": "ENT-028 → SRC-V2-024", "resolution": "corrected_to SRC-024", "basis": "SRC-024 (V1) is the Waitangi Tribunal maunga/awa document explicitly supporting Mākeo. No SRC-V2-024 record exists."},
    {"ref": "ENT-029 → SRC-V2-024", "resolution": "corrected_to SRC-024", "basis": "same"},
    {"ref": "ENT-030 → SRC-V2-024", "resolution": "corrected_to SRC-024", "basis": "same"},
    {"ref": "ENT-037 → SRC-023", "resolution": "restored SRC-023", "basis": "V1 SRC-023 (Wikipedia full article) supports Tūtāmure and Poutōtara material."},
    {"ref": "ENT-038 → SRC-021", "resolution": "restored SRC-021", "basis": "V1 SRC-021 supports Tautūrangi and Kapuarangi."},
    {"ref": "ENT-038 → SRC-023", "resolution": "restored SRC-023", "basis": "same"},
    {"ref": "ENT-041 → SRC-025", "resolution": "restored SRC-025", "basis": "V1 SRC-025 is the Whakatōhea iwi settlement page."},
    {"ref": "REL-V2-009 → SRC-V2-024", "resolution": "corrected_to SRC-024", "basis": "same"},
    {"ref": "AST-V2-005 → SRC-V2-024", "resolution": "corrected_to SRC-024", "basis": "same"},
    {"ref": "EVT-001 → SRC-021", "resolution": "restored SRC-021", "basis": "same"},
    {"ref": "EVT-002 → SRC-021", "resolution": "restored SRC-021", "basis": "same"}
  ],
  "structural_findings": [
    "V2 dropped all eight wharenui entities (ENT-016 to ENT-023) that existed in V1. Restored in V3.",
    "V2 dropped all four tūpuna entities (ENT-024 to ENT-027) that existed in V1, while still referencing ENT-025, ENT-026, ENT-027 in relationships and events. Restored in V3.",
    "V2 dropped 10 V1 assertions without documented reason (AST-002 to AST-008, AST-012, AST-014, AST-015). Restored in V3.",
    "V2 dropped 4 V1 events without documented reason (EVT-003, EVT-004, EVT-009, EVT-010). Restored in V3.",
    "V2 dropped 12 V1 sources (SRC-007, 010, 011, 012, 013, 019, 020, 021, 022, 023, 024, 025) without documented reason. Restored in V3.",
    "V2 contained 11 broken source references. All resolved in V3 by restoring V1 sources and correcting SRC-V2-024 to SRC-024.",
    "V1 REL-022 (blanket Mākeo relationship) was intentionally superseded by V2's source-specific approach. Not restored.",
    "V1 REL-006 (Te Ūpokorehe is_hapū_of) was rekeyed to REL-V2-001 with contested status preserved. Contested classification not restored to definitive."
  ]
}
```

---

## B. V3 Dataset

### `entities_v3.json`

```json
{
  "version": "3.1",
  "generated": "2026-12-04",
  "entities": [
    {"entity_id":"ENT-001","entity_type":"iwi","primary_name":"Whakatōhea","description":"Māori iwi of the eastern Bay of Plenty centred on Ōpōtiki. Traditional territory is described in multiple, source-specific ways (AST-V2-001, AST-V2-002). The iwi comprises a contemporary set of recognised hapū, but historical records refer to a much larger number of hapū and smaller groups.","context":"Recognised iwi in the Māori Fisheries Act 2004. Population: 12,177 (Census 2013); over 16,000 members per 2024 parliamentary statement.","location_information":"Eastern Bay of Plenty, North Island, New Zealand.","source_references":["SRC-001","SRC-002","SRC-003","SRC-004","SRC-V2-029"]},
    {"entity_id":"ENT-002","entity_type":"hapū","primary_name":"Ngāti Rua","description":"Hapū of Whakatōhea. Also recorded as Ngāti Ruatākenga (Māori Maps) and Ngāti Ruatākena (other V3 sources). Descended from Ruatakena. In pre-colonial times maintained the eastern boundary of Whakatōhea.","context":"One of the six hapū represented on the Whakatōhea Māori Trust Board from 1952. Principal hapū of Ōmarumutu marae.","location_information":"Ōmarumutu; eastern Whakatōhea rohe.","source_references":["SRC-001","SRC-003","SRC-014","SRC-V2-030","SRC-V3-044"]},
    {"entity_id":"ENT-003","entity_type":"hapū","primary_name":"Ngāi Tamahaua","description":"Hapū of Whakatōhea. Also known as Ngāi Tama. Descended from Tamahauā.","context":"One of the six hapū represented on the Whakatōhea Māori Trust Board from 1952.","location_information":"Ōpape.","source_references":["SRC-001","SRC-003","SRC-014"]},
    {"entity_id":"ENT-004","entity_type":"hapū","primary_name":"Ngāti Patumoana","description":"Hapū of Whakatōhea. Also referred to as Ngāti Patu.","context":"One of the six hapū represented on the Whakatōhea Māori Trust Board from 1952.","location_information":"Waiaua.","source_references":["SRC-001","SRC-003","SRC-014"]},
    {"entity_id":"ENT-005","entity_type":"hapū","primary_name":"Ngāti Ngāhere","description":"Hapū of Whakatōhea.","context":"One of the six hapū represented on the Whakatōhea Māori Trust Board from 1952.","location_information":"Te Rere, Ōpōtiki.","source_references":["SRC-001","SRC-003","SRC-014"]},
    {"entity_id":"ENT-006","entity_type":"hapū","primary_name":"Ngāti Ira","description":"Hapū of Whakatōhea. Also referred to as Ngāti Irapuaia.","context":"One of the six hapū represented on the Whakatōhea Māori Trust Board from 1952. Closely associated with the Waiōweka River.","location_information":"Ōpeke (Waioeka).","source_references":["SRC-001","SRC-003","SRC-014","SRC-V2-030"]},
    {"entity_id":"ENT-007","entity_type":"hapū_or_iwi","primary_name":"Te Ūpokorehe","description":"A tribal group centred on Ōhiwa Harbour and Waiotahe. Its status is contested: described in some sources as a hapū of Whakatōhea, and in other sources as an iwi in its own right with separate whakapapa lines. The Supreme Court in 2025 explicitly declined to determine whether Te Ūpokorehe is a hapū or an iwi.","context":"Included as one of the six entities in the poutarāwhare adopted by the pūkenga in the 2025 Supreme Court takutai moana litigation, but that court made no ruling on its status. Represented by Te Upokorehe Iwi Resource Management Team for RMA purposes.","location_information":"Ōhiwa Harbour; Kutarere; Waiotahe; Roimata; Maromahue.","source_references":["SRC-V2-027","SRC-V2-028","SRC-V2-029","SRC-017"]},
    {"entity_id":"ENT-V2-051","entity_type":"hapū","primary_name":"Ngāti Muriwai","description":"A group recognised in some contexts as a seventh hapū of Whakatōhea. Its separate hapū status and relationship to Ngāti Rua are contested.","context":"The Waitangi Tribunal noted the contemporary hapū landscape is 'five, six or seven hapū'. Evidence refers to a split from Ngāti Muriwai-a-Rua in the 1870s.","location_information":"Ōmarumutu; Ōpape.","source_references":["SRC-V2-029","SRC-V2-042"]},
    {"entity_id":"ENT-008","entity_type":"marae","primary_name":"Ōmarumutu","description":"Marae of Whakatōhea. Principal hapū: Ngāti Ruatākenga (also known as Ngāti Rua). Wharenui: Tūtāmure; wharekai: Hine-i-Kauia. Māori Maps records ancestral connections to Mātaatua and Nukutere waka, Mākeo and the Waiaua awa.","context":"Active and functional. Connects ancestrally to Mataatua and Nukutere waka, the maunga Mākeo, and the awa Waiaua.","location_information":"24 Ōmarumutu Road, Ōmarumutu.","source_references":["SRC-003","SRC-014","SRC-V2-026","SRC-V3-044","SRC-V3-052"]},
    {"entity_id":"ENT-009","entity_type":"marae","primary_name":"Ōpape","description":"Marae of Whakatōhea. Principal hapū: Ngāi Tamahaua (also known as Ngāi Tama). Wharenui: Muriwai; wharekai: Tapairu. Māori Maps records ancestral connections to Mātaatua and Nukutere waka, Tarakeha and Opepe awa.","context":"Active and functional. Located within the Ōpape Native Reserve area.","location_information":"76C Ōpape Road, Ōpape.","source_references":["SRC-003","SRC-014","SRC-V3-045"]},
    {"entity_id":"ENT-010","entity_type":"marae","primary_name":"Waiaua","description":"Marae of Whakatōhea. Principal hapū: Ngāti Patumoana; Māori Maps lists the hapū as “Ngāti Patumoana (Ngāti Patu)”. Wharenui: Ruamoko (opened 1899); wharekai: Te Puritanga. Māori Maps records Mākeo and Waiaua as ancestral connections.","context":"Active and functional.","location_information":"203 Old Motu Road, Waiaua.","source_references":["SRC-003","SRC-014","SRC-016","SRC-V3-046","SRC-V3-052"]},
    {"entity_id":"ENT-011","entity_type":"marae","primary_name":"Te Rere","description":"Marae of Whakatōhea, listed by Māori Maps as Terere and located at 50A Te Rere Pā Road. Principal hapū: Ngāti Ngāhere. Wharenui: Te Iringa; wharekai: Whiripare. The profile records Maungarangi and Ōtara and Pakihi awa.","context":"Active and functional. Also recorded as Terere.","location_information":"50A Te Rere Pā Road, Ōpōtiki.","source_references":["SRC-003","SRC-014","SRC-V3-047","SRC-V3-053"]},
    {"entity_id":"ENT-012","entity_type":"marae","primary_name":"Ōpeke","description":"Marae of Whakatōhea. Māori Maps identifies the hapū as Ngāti Īrapuaia (also known as Ngāti Ira). Wharenui: Irapuaia; wharekai: Te Kurapare. The profile records Mātiti and Ruahema as maunga and Te Awa a Tamatea (also Waioweka) as awa.","context":"Active and functional. Also recorded as Opekerau / Waioeka.","location_information":"18–20 Waioeka Pā Road, Waioeka.","source_references":["SRC-003","SRC-014","SRC-V3-048"]},
    {"entity_id":"ENT-013","entity_type":"marae","primary_name":"Roimata","description":"Marae on the shores of Ōhiwa Harbour and the westernmost marae in the Whakatōhea rohe. Principal hapū: Te Ūpokorehe. Wharenui: Te Ao Marama. Wharekai: Umu Tao Noa a Tairongo (preferred local spelling; Māori Maps displays “Te Umutao Noa a Tairongo”). Māori Maps records Hiwarau, Te Karaka and Tairongo.","context":"Active and functional. Connects ancestrally to Mataatua waka, the maunga Hiwarau, the awa Te Karaka, and the moana Tairongo.","location_information":"200 Hiwarau Road, Kutarere.","source_references":["SRC-003","SRC-014","SRC-V2-026","SRC-V3-049","SRC-V3-053"]},
    {"entity_id":"ENT-014","entity_type":"marae","primary_name":"Kutarere","description":"Marae of Te Ūpokorehe, Whakatōhea. Wharenui: Te Poho o Tamaterangi; wharekai: Ani-i-waho. Māori Maps records Tirotirowhitu and the Kutarere awa as ancestral connections.","context":"Active and functional. Connects ancestrally to Mataatua and Nukutere waka, the maunga Tirotirowhitu, and the awa Kutarere.","location_information":"435 State Highway 2, Kutarere.","source_references":["SRC-003","SRC-014","SRC-V2-026","SRC-V3-050"]},
    {"entity_id":"ENT-015","entity_type":"marae","primary_name":"Maromahue","description":"Marae of Te Ūpokorehe at the mouth of the Waiotahe Valley. Wharenui: Te Poho o Kahungunu (built 1916; Māori Maps also spells the name Kahungunui in its prose); wharekai: Pouwharekura. Māori Maps records Pukenui-o-raho and the Waiotahe/Waiotahi awa.","context":"Active and functional. Sits within the traditional passageway that Tūhoe used to access Ōhiwa Harbour from Te Urewera. Connects ancestrally to Mataatua and Nukutere waka, the maunga Pukenui-o-raho, and the awa Waiotahe.","location_information":"323 Waiotahe Valley Road, Ōpōtiki.","source_references":["SRC-003","SRC-014","SRC-018","SRC-V2-026","SRC-V3-051"]},
    {"entity_id":"ENT-016","entity_type":"wharenui","primary_name":"Tūtāmure","description":"Meeting house at Ōmarumutu marae.","context":"Named after the ancestor Tūtāmure. Dining room is named Hine-i-kauia.","location_information":"Ōmarumutu marae, Ōmarumutu.","source_references":["SRC-014","SRC-023","SRC-V3-044"]},
    {"entity_id":"ENT-017","entity_type":"wharenui","primary_name":"Muriwai","description":"Meeting house at Ōpape marae.","context":"Named after the ancestress Muriwai.","location_information":"Ōpape marae, Ōpape.","source_references":["SRC-014","SRC-V3-045"]},
    {"entity_id":"ENT-018","entity_type":"wharenui","primary_name":"Ruamoko","description":"Meeting house at Waiaua marae; Māori Maps reports it opened in 1899.","context":null,"location_information":"Waiaua marae, Waiaua.","source_references":["SRC-014","SRC-016","SRC-V3-046"]},
    {"entity_id":"ENT-019","entity_type":"wharenui","primary_name":"Te Iringa","description":"Meeting house at Te Rere marae.","context":null,"location_information":"Te Rere marae, Ōpōtiki.","source_references":["SRC-014","SRC-V3-047"]},
    {"entity_id":"ENT-020","entity_type":"wharenui","primary_name":"Irapuaia","description":"Meeting house at Ōpeke marae.","context":"Dining hall: Te Kurapare.","location_information":"Ōpeke marae, Waioeka.","source_references":["SRC-014","SRC-016","SRC-V3-048"]},
    {"entity_id":"ENT-021","entity_type":"wharenui","primary_name":"Te Ao Marama","description":"Meeting house at Roimata marae.","context":null,"location_information":"Roimata marae, Kutarere.","source_references":["SRC-014","SRC-V3-049"]},
    {"entity_id":"ENT-022","entity_type":"wharenui","primary_name":"Te Poho o Tamaterangi","description":"Meeting house at Kutarere marae.","context":"Named after Tamaterangi, connected to Kahungunu.","location_information":"Kutarere marae, Kutarere.","source_references":["SRC-014","SRC-018","SRC-V3-050"]},
    {"entity_id":"ENT-023","entity_type":"wharenui","primary_name":"Te Poho o Kahungunu","description":"Meeting house at Maromahue marae, built in 1916. Māori Maps uses both “Te Poho o Kahungunui” in its prose and “Te Poho o Kahungunu” in its key information; preserve the profile’s spelling difference.","context":"Includes whakaio of Tūtāmure, his brother Tamataipunoa, and his Ngāti Kahungunu wife Tauheikuri.","location_information":"Maromahue marae, Ōpōtiki.","source_references":["SRC-018","SRC-V3-051"]},
    {"entity_id":"ENT-024","entity_type":"tūpuna","primary_name":"Tarawa","description":"One of the earliest ancestors of Whakatōhea. Arrived from Hawaiki. Eponymous ancestor of Ngāi Tū people, Ngāi Tama, Ngāti Patu, Ngāti Rua, and Ngāti Ngāhere.","context":"According to tradition, he swam to New Zealand and landed at Paerātā, east of the Waiōtahe River. Released two pet fish in a spring that became known as Ōpōtiki-mai-tawhiti.","location_information":"Paerātā; Ōpōtiki.","source_references":["SRC-007","SRC-021","SRC-022"]},
    {"entity_id":"ENT-025","entity_type":"tūpuna","primary_name":"Tautūrangi","description":"Ancestor who arrived on the Nukutere waka, approximately 26 generations before 1900. Founder of Te Wakanui people.","context":"The Nukutere waka made landfall at a rocky cove and was moored to a flat white rock named Te Rangi. Tautūrangi sailed to Te Kōtukutuku and went up the Waiaua Valley to Kapuarangi, where he installed his atua Tamaīwaho.","location_information":"Te Rangi; Waiaua Valley; Kapuarangi.","source_references":["SRC-007","SRC-008","SRC-021"]},
    {"entity_id":"ENT-026","entity_type":"tūpuna","primary_name":"Muriwai","description":"Female ancestor who arrived on the Mataatua waka. Known for her tenacity and stubbornness, from which Whakatōhea derives its name.","context":"Daughter of Wekanui and Irākewa. Her famous words 'kia tū whakatāne au i ahau' gave Whakatāne its name. Her union with Tūtāmure laid the foundation for Whakatōhea.","location_information":"Whakatāne; Ōpōtiki.","source_references":["SRC-003","SRC-006","SRC-021","SRC-022"]},
    {"entity_id":"ENT-027","entity_type":"tūpuna","primary_name":"Tūtāmure","description":"Ancestor of the Nukutere waka line. His union with Hineīkauia (daughter of Muriwai) laid the foundation for Whakatōhea.","context":"He established the eastern boundary between Te Wakanui and Ngāi Tai at Tōrere. Led an attack against Ngāti Kahungunu's pā at Maungakāhia. His people became known as Te Panenehu ('the buried heads').","location_information":"Tōrere; Maungakāhia; Waiaua.","source_references":["SRC-006","SRC-021","SRC-023"]},
    {"entity_id":"ENT-028","entity_type":"maunga","primary_name":"Mākeo","description":"Mountain inland from Waiaua and Ōmarumutu. Associated in pepeha with Ngāti Rua (Ōmarumutu) and with Waiaua. A Waitangi Tribunal document records that Mākeo became the mountain for all hapū following raupatu, but that broader iwi-level statement is recorded as source-specific and is not treated as a blanket customary relationship for every hapū.","context":"Central geographical feature between Waiaua and Ōmarumutu.","location_information":"Inland from Waiaua / Ōmarumutu.","source_references":["SRC-024","SRC-V2-026"]},
    {"entity_id":"ENT-029","entity_type":"maunga","primary_name":"Tarakeha","description":"Fortified ridge pā and mountain between Ōpape and Awaawakino. Eastern boundary marker of Whakatōhea territory. Associated with Ngāi Tamahaua.","context":"Recorded as the maunga for Ngāi Tamahaua in some sources.","location_information":"Between Ōpape and Awaawakino.","source_references":["SRC-005","SRC-015","SRC-024"]},
    {"entity_id":"ENT-030","entity_type":"awa","primary_name":"Waiaua River","description":"River in the Whakatōhea rohe, flowing to the sea at Waiaua. Associated with Ngāti Patumoana and with Ōmarumutu/Ngāti Rua in pepeha.","context":"The Waiaua estuary is about 7 km east of Ōpōtiki.","location_information":"Waiaua.","source_references":["SRC-005","SRC-024","SRC-V2-026"]},
    {"entity_id":"ENT-031","entity_type":"awa","primary_name":"Waiōweka River","description":"River in the Whakatōhea rohe. Closely associated with Ngāti Ira hapū.","context":"Joins with the Ōtara River at Pākōwhai, where Ōpōtiki township is located.","location_information":"Ōpōtiki.","source_references":["SRC-005","SRC-V2-030"]},
    {"entity_id":"ENT-032","entity_type":"awa","primary_name":"Ōtara River","description":"River in the Whakatōhea rohe. Joins with the Waiōweka River at Pākōwhai.","context":null,"location_information":"Ōpōtiki.","source_references":["SRC-005"]},
    {"entity_id":"ENT-033","entity_type":"awa","primary_name":"Waiōtahe River","description":"River east of Ōhiwa. Famous for shellfish. Associated with Maromahue marae and Te Ūpokorehe.","context":null,"location_information":"East of Ōhiwa Harbour.","source_references":["SRC-005","SRC-V2-026"]},
    {"entity_id":"ENT-034","entity_type":"harbour","primary_name":"Ōhiwa Harbour","description":"Harbour in the Whakatōhea rohe, described as 'the daughter of Whakatōhea'. A significant source of kaimoana and a focus of Te Ūpokorehe kaitiakitanga.","context":"Western boundary of Whakatōhea territory is Maraetōtara at Ōhope.","location_information":"Western Bay of Plenty.","source_references":["SRC-005","SRC-V2-027"]},
    {"entity_id":"ENT-035","entity_type":"pā","primary_name":"Pākōwhai","description":"Pā and settlement at the centre of Whakatōhea territory, where the Waiōweka and Ōtara rivers join. The township of Ōpōtiki was established here.","context":"Bombarded by a Crown warship in 1865.","location_information":"Ōpōtiki.","source_references":["SRC-005","SRC-004"]},
    {"entity_id":"ENT-036","entity_type":"pā","primary_name":"Tarakeha","description":"Fortified ridge pā between Ōpape and Awaawakino. Eastern boundary of Whakatōhea.","context":null,"location_information":"Between Ōpape and Awaawakino.","source_references":["SRC-005"]},
    {"entity_id":"ENT-037","entity_type":"pā","primary_name":"Poutōtara","description":"Pā established by Tautūrangi inland at Waiaua to defend against Ngāti Kahungunu attacks.","context":null,"location_information":"Inland at Waiaua.","source_references":["SRC-023"]},
    {"entity_id":"ENT-038","entity_type":"wāhi_tapu","primary_name":"Kapuarangi","description":"High point in the Waiaua Valley where Tautūrangi installed his atua Tamaīwaho.","context":"Wāhi tapu.","location_information":"Waiaua Valley.","source_references":["SRC-021","SRC-023"]},
    {"entity_id":"ENT-039","entity_type":"organisation","primary_name":"Te Tāwharau o Te Whakatōhea Trust","description":"Post-Treaty settlement governance entity (PSGE) for Whakatōhea. Legal entity: Trust. Governance: up to two hapū Trustees for each hapū listed in the Sixth Schedule, up to three general Whakatōhea Trustees, and up to one Rangatahi Trustee.","context":"Deed of Settlement signed 27 May 2023. First elected trustees succeeded Establishment Trustees on 9 March 2024.","location_information":"Ōpōtiki.","source_references":["SRC-017","SRC-V2-037","SRC-V2-035"]},
    {"entity_id":"ENT-040","entity_type":"organisation","primary_name":"Te Tauwharau o te Whakatōhea","description":"Mandated iwi organisation in the Māori Fisheries Act 2004. Iwi Aquaculture Organisation. Represents Whakatōhea as an 'iwi authority' for the purposes of the Resource Management Act 1991.","context":"Legal entity: Charitable Trust. Governance: two representatives from each of six hapū.","location_information":"122 St John Street, Ōpōtiki.","source_references":["SRC-017"]},
    {"entity_id":"ENT-041","entity_type":"organisation","primary_name":"Whakatōhea Māori Trust Board","description":"Historical trust board established in 1952 under the Maori Purposes Act 1949 (Section 26). Administered assets and liabilities until transition into Te Tāwharau o Te Whakatōhea.","context":"Inaugural meeting held at Te Rere on 26 March 1950; 12 members elected, two to represent each of the six hapū. Formally recognised when the tribe resolved to purchase J.G. Murray's farm on 1 October 1952.","location_information":"Ōpōtiki.","source_references":["SRC-017","SRC-V2-038","SRC-025"]},
    {"entity_id":"ENT-042","entity_type":"organisation","primary_name":"Whakatōhea Pre-Settlement Claims Trust","description":"Pre-settlement trust that was the mandated body for negotiations from 2016 until the settlement was reached.","context":"Crown recognised its deed of mandate in December 2016. A Waitangi Tribunal urgent inquiry in 2017 found the Crown's recognition process was not fair, reasonable or made in good faith.","location_information":null,"source_references":["SRC-017","SRC-V2-033"]},
    {"entity_id":"ENT-043","entity_type":"organisation","primary_name":"Te Upokorehe Iwi Resource Management Team","description":"Group representing Te Ūpokorehe for the purposes of the Resource Management Act 1991.","context":"Area of Interest commences at Marae Tōtara at Ōhope, turning inland to Puhikoko, Pukemoremore, Mapouriki, following the Waimana Stream to Tautautahi, Kaharoa, Waioeka River to the sea, and back along the shoreline to Ōhiwa Harbour.","location_information":"Kutarere.","source_references":["SRC-017"]},
    {"entity_id":"ENT-V2-044","entity_type":"maunga","primary_name":"Hiwarau","description":"Mountain associated with Roimata marae and Te Ūpokorehe.","context":"Recorded as the maunga for Roimata marae.","location_information":"Ōhiwa Harbour area.","source_references":["SRC-V2-026"]},
    {"entity_id":"ENT-V2-045","entity_type":"maunga","primary_name":"Tirotirowhitu","description":"Mountain associated with Kutarere marae and Te Ūpokorehe.","context":"Recorded as the maunga for Kutarere marae. Also referred to as Tirotirowhetu.","location_information":"Kutarere area.","source_references":["SRC-V2-026","SRC-V2-039"]},
    {"entity_id":"ENT-V2-046","entity_type":"maunga","primary_name":"Pukenui-o-raho","description":"Mountain associated with Maromahue marae and Te Ūpokorehe.","context":"Recorded as the maunga for Maromahue marae.","location_information":"Waiotahe Valley.","source_references":["SRC-V2-026"]},
    {"entity_id":"ENT-V2-047","entity_type":"awa","primary_name":"Te Karaka","description":"Stream or river associated with Roimata marae and Te Ūpokorehe.","context":"Recorded as the awa for Roimata marae. One of the streams important to Te Ūpokorehe in Ōhiwa Harbour.","location_information":"Ōhiwa Harbour area.","source_references":["SRC-V2-026","SRC-V2-039"]},
    {"entity_id":"ENT-V2-048","entity_type":"awa","primary_name":"Kakaho","description":"Stream important to Te Ūpokorehe in the Ōhiwa Harbour area.","context":"Listed among streams of particular importance to Te Ūpokorehe.","location_information":"Ōhiwa Harbour.","source_references":["SRC-V2-039"]},
    {"entity_id":"ENT-V2-049","entity_type":"moana","primary_name":"Tairongo","description":"Harbour or coastal area associated with Roimata marae and Te Ūpokorehe.","context":"Recorded as the moana for Roimata marae.","location_information":"Ōhiwa Harbour area.","source_references":["SRC-V2-026"]},
    {"entity_id":"ENT-V2-050","entity_type":"pā","primary_name":"Te Tarata","description":"Pā where Crown forces attacked Whakatōhea on 5 October 1865. Approximately 35 Whakatōhea warriors were killed and up to 40 wounded. The pā was destroyed and the dead buried in its trenches.","context":"Also referred to as Te Tarata Pā.","location_information":"Ōpōtiki area.","source_references":["SRC-V2-030","SRC-V2-031"]},
    {"entity_id":"ENT-V2-052","entity_type":"maunga","primary_name":"Maungarangi","description":"Mountain associated with Ngāti Ngāhere hapū in some records.","context":"Recorded in a Wikipedia table as the maunga for Ngāti Ngāhere.","location_information":null,"source_references":["SRC-015"]},
    {"entity_id":"ENT-V2-054","entity_type":"organisation","primary_name":"Whakatōhea Raupatu Negotiating Committee","description":"Committee that represented Whakatōhea in negotiations with the Crown in the mid-1990s, leading to the 1996 Deed of Settlement that was not ratified and was terminated in 1998.","context":null,"location_information":null,"source_references":["SRC-V2-033"]},
    {"entity_id":"ENT-V2-056","entity_type":"organisation","primary_name":"Whakatōhea Kaitiaki Forum","description":"Statutory forum established under the Whakatōhea Claims Settlement Act 2024 as part of natural resources arrangements.","context":null,"location_information":null,"source_references":["SRC-009","SRC-V2-036"]},
    {"entity_id":"ENT-V3-057","entity_type":"pā","primary_name":"Te Pahi","description":"Fortified pā of Ngāti Ngāhere, situated at the confluence of the Waiaua River and Te Māpara stream.","context":null,"location_information":null,"source_references":["SRC-V3-052"]},
    {"entity_id":"ENT-V3-058","entity_type":"wharekai","primary_name":"Hine-i-Kauia","description":"Wharekai associated with Ōmarumutu Marae.","context":null,"location_information":null,"source_references":["SRC-V3-044","SRC-V3-052"]},
    {"entity_id":"ENT-V3-059","entity_type":"wharekai","primary_name":"Tapairu","description":"Wharekai associated with Ōpape Marae.","context":null,"location_information":null,"source_references":["SRC-V3-045"]},
    {"entity_id":"ENT-V3-060","entity_type":"wharekai","primary_name":"Te Puritanga","description":"Wharekai associated with Waiaua Marae.","context":null,"location_information":null,"source_references":["SRC-V3-046","SRC-V3-052"]},
    {"entity_id":"ENT-V3-061","entity_type":"wharekai","primary_name":"Whiripare","description":"Wharekai associated with Terere/Te Rere Marae.","context":null,"location_information":null,"source_references":["SRC-V3-047"]},
    {"entity_id":"ENT-V3-062","entity_type":"wharekai","primary_name":"Te Kurapare","description":"Wharekai associated with Ōpeke Marae.","context":null,"location_information":null,"source_references":["SRC-V3-048"]},
    {"entity_id":"ENT-V3-063","entity_type":"wharekai","primary_name":"Umu Tao Noa a Tairongo","description":"Wharekai associated with Roimata Marae. Preferred display spelling supplied by local reviewer; Māori Maps source spelling is retained as a name variant.","context":null,"location_information":null,"source_references":["SRC-V3-049","SRC-V3-053"]},
    {"entity_id":"ENT-V3-064","entity_type":"wharekai","primary_name":"Ani-i-waho","description":"Wharekai associated with Kutarere Marae.","context":null,"location_information":null,"source_references":["SRC-V3-050"]},
    {"entity_id":"ENT-V3-065","entity_type":"wharekai","primary_name":"Pouwharekura","description":"Wharekai associated with Maromahue Marae.","context":null,"location_information":null,"source_references":["SRC-V3-051"]},
    {"entity_id":"ENT-V3-066","entity_type":"awa","primary_name":"Te Māpara stream","description":"Stream named as the other side of the confluence where Te Pahi was situated.","context":null,"location_information":null,"source_references":["SRC-V3-052"]},
    {"entity_id":"ENT-V3-067","entity_type":"awa","primary_name":"Opepe","description":"Awa listed by Māori Maps as an ancestral connection of Ōpape Marae.","context":null,"location_information":null,"source_references":["SRC-V3-045"]},
    {"entity_id":"ENT-V3-068","entity_type":"awa","primary_name":"Pakihi","description":"Awa listed by Māori Maps as an ancestral connection of Terere Marae.","context":null,"location_information":null,"source_references":["SRC-V3-047"]},
    {"entity_id":"ENT-V3-069","entity_type":"maunga","primary_name":"Mātiti","description":"Maunga listed by Māori Maps as an ancestral connection of Ōpeke Marae.","context":null,"location_information":null,"source_references":["SRC-V3-048"]},
    {"entity_id":"ENT-V3-070","entity_type":"maunga","primary_name":"Ruahema","description":"Maunga listed by Māori Maps as an ancestral connection of Ōpeke Marae.","context":null,"location_information":null,"source_references":["SRC-V3-048"]},
    {"entity_id":"ENT-V3-071","entity_type":"awa","primary_name":"Kutarere awa","description":"Awa identified by Māori Maps as an ancestral connection of Kutarere Marae; kept distinct from the marae entity Kutarere.","context":null,"location_information":null,"source_references":["SRC-V3-050"]}
  ]
}
```

### `relationships_v3.json`

```json
{
  "version": "3.1",
  "generated": "2026-12-04",
  "relationships": [
    {"relationship_id":"REL-001","subject_entity_id":"ENT-002","relationship_type":"whakapapa_relationship","object_entity_id":"ENT-001","relationship_context":"Ngāti Rua is a recognised hapū of Whakatōhea.","historical_or_temporal_context":"Contemporary recognition; historical presence pre-dates 1952.","relationship_scope":"hapū_of_iwi","source_references":["SRC-001","SRC-003"],"verification_status":"corroborated","dispute_status":"not_disputed"},
    {"relationship_id":"REL-002","subject_entity_id":"ENT-003","relationship_type":"whakapapa_relationship","object_entity_id":"ENT-001","relationship_context":"Ngāi Tamahaua is a recognised hapū of Whakatōhea.","historical_or_temporal_context":"Contemporary recognition.","relationship_scope":"hapū_of_iwi","source_references":["SRC-001","SRC-003"],"verification_status":"corroborated","dispute_status":"not_disputed"},
    {"relationship_id":"REL-003","subject_entity_id":"ENT-004","relationship_type":"whakapapa_relationship","object_entity_id":"ENT-001","relationship_context":"Ngāti Patumoana is a recognised hapū of Whakatōhea.","historical_or_temporal_context":"Contemporary recognition.","relationship_scope":"hapū_of_iwi","source_references":["SRC-001","SRC-003"],"verification_status":"corroborated","dispute_status":"not_disputed"},
    {"relationship_id":"REL-004","subject_entity_id":"ENT-005","relationship_type":"whakapapa_relationship","object_entity_id":"ENT-001","relationship_context":"Ngāti Ngāhere is a recognised hapū of Whakatōhea.","historical_or_temporal_context":"Contemporary recognition.","relationship_scope":"hapū_of_iwi","source_references":["SRC-001","SRC-003"],"verification_status":"corroborated","dispute_status":"not_disputed"},
    {"relationship_id":"REL-005","subject_entity_id":"ENT-006","relationship_type":"whakapapa_relationship","object_entity_id":"ENT-001","relationship_context":"Ngāti Ira is a recognised hapū of Whakatōhea.","historical_or_temporal_context":"Contemporary recognition.","relationship_scope":"hapū_of_iwi","source_references":["SRC-001","SRC-003"],"verification_status":"corroborated","dispute_status":"not_disputed"},
    {"relationship_id":"REL-V2-001","subject_entity_id":"ENT-007","relationship_type":"contested_relationship","object_entity_id":"ENT-001","relationship_context":"Te Ūpokorehe is described in some sources as a hapū of Whakatōhea and in others as an iwi in its own right. The Supreme Court in 2025 declined to determine the question.","historical_or_temporal_context":"Contested since at least the 19th century; unresolved as of 2025.","relationship_scope":"hapū_or_iwi","source_references":["SRC-V2-027","SRC-V2-029"],"verification_status":"disputed","dispute_status":"unresolved"},
    {"relationship_id":"REL-V2-002","subject_entity_id":"ENT-V2-051","relationship_type":"contested_relationship","object_entity_id":"ENT-001","relationship_context":"Ngāti Muriwai is described in some evidence as a seventh hapū of Whakatōhea, but its separate status is contested.","historical_or_temporal_context":"Split from Ngāti Muriwai-a-Rua in the 1870s is referred to in evidence.","relationship_scope":"hapū_or_group","source_references":["SRC-V2-029","SRC-V2-042"],"verification_status":"disputed","dispute_status":"unresolved"},
    {"relationship_id":"REL-007","subject_entity_id":"ENT-008","relationship_type":"marae_association","object_entity_id":"ENT-002","relationship_context":"Ōmarumutu marae is the principal marae of Ngāti Rua.","historical_or_temporal_context":"Contemporary and historical.","relationship_scope":"principal_hapū","source_references":["SRC-V2-026","SRC-014","SRC-V3-044"],"verification_status":"corroborated","dispute_status":"not_disputed"},
    {"relationship_id":"REL-008","subject_entity_id":"ENT-009","relationship_type":"marae_association","object_entity_id":"ENT-003","relationship_context":"Ōpape marae is associated with Ngāi Tamahaua.","historical_or_temporal_context":"Contemporary.","relationship_scope":"principal_hapū","source_references":["SRC-014","SRC-V3-045"],"verification_status":"source_supported","dispute_status":"not_disputed"},
    {"relationship_id":"REL-009","subject_entity_id":"ENT-010","relationship_type":"marae_association","object_entity_id":"ENT-004","relationship_context":"Waiaua marae is associated with Ngāti Patumoana.","historical_or_temporal_context":"Contemporary.","relationship_scope":"principal_hapū","source_references":["SRC-014","SRC-V3-046"],"verification_status":"source_supported","dispute_status":"not_disputed"},
    {"relationship_id":"REL-010","subject_entity_id":"ENT-011","relationship_type":"marae_association","object_entity_id":"ENT-005","relationship_context":"Te Rere marae is associated with Ngāti Ngāhere.","historical_or_temporal_context":"Contemporary.","relationship_scope":"principal_hapū","source_references":["SRC-014","SRC-V3-047"],"verification_status":"source_supported","dispute_status":"not_disputed"},
    {"relationship_id":"REL-011","subject_entity_id":"ENT-012","relationship_type":"marae_association","object_entity_id":"ENT-006","relationship_context":"Ōpeke marae is associated with Ngāti Ira.","historical_or_temporal_context":"Contemporary.","relationship_scope":"principal_hapū","source_references":["SRC-014","SRC-V3-048"],"verification_status":"source_supported","dispute_status":"not_disputed"},
    {"relationship_id":"REL-014","subject_entity_id":"ENT-016","relationship_type":"wharenui_of_marae","object_entity_id":"ENT-008","relationship_context":"Tūtāmure is the meeting house at Ōmarumutu marae.","historical_or_temporal_context":null,"relationship_scope":"wharenui_marae","source_references":["SRC-014","SRC-023","SRC-V3-044"],"verification_status":"corroborated","dispute_status":"not_disputed"},
    {"relationship_id":"REL-015","subject_entity_id":"ENT-017","relationship_type":"wharenui_of_marae","object_entity_id":"ENT-009","relationship_context":"Muriwai is the meeting house at Ōpape marae.","historical_or_temporal_context":null,"relationship_scope":"wharenui_marae","source_references":["SRC-014","SRC-V3-045"],"verification_status":"source_supported","dispute_status":"not_disputed"},
    {"relationship_id":"REL-016","subject_entity_id":"ENT-018","relationship_type":"wharenui_of_marae","object_entity_id":"ENT-010","relationship_context":"Ruamoko is the meeting house at Waiaua marae.","historical_or_temporal_context":null,"relationship_scope":"wharenui_marae","source_references":["SRC-014","SRC-016","SRC-V3-046"],"verification_status":"corroborated","dispute_status":"not_disputed"},
    {"relationship_id":"REL-017","subject_entity_id":"ENT-023","relationship_type":"wharenui_of_marae","object_entity_id":"ENT-015","relationship_context":"Te Poho o Kahungunu is the meeting house at Maromahue marae.","historical_or_temporal_context":null,"relationship_scope":"wharenui_marae","source_references":["SRC-018","SRC-V3-051"],"verification_status":"source_supported","dispute_status":"not_disputed"},
    {"relationship_id":"REL-018","subject_entity_id":"ENT-026","relationship_type":"whakapapa_relationship","object_entity_id":"ENT-001","relationship_context":"Muriwai is a central ancestress of Whakatōhea.","historical_or_temporal_context":null,"relationship_scope":"tūpuna_of_iwi","source_references":["SRC-006","SRC-021"],"verification_status":"corroborated","dispute_status":"not_disputed"},
    {"relationship_id":"REL-019","subject_entity_id":"ENT-027","relationship_type":"whakapapa_relationship","object_entity_id":"ENT-001","relationship_context":"Tūtāmure is a central ancestor of Whakatōhea.","historical_or_temporal_context":null,"relationship_scope":"tūpuna_of_iwi","source_references":["SRC-006","SRC-021"],"verification_status":"corroborated","dispute_status":"not_disputed"},
    {"relationship_id":"REL-020","subject_entity_id":"ENT-024","relationship_type":"whakapapa_relationship","object_entity_id":"ENT-001","relationship_context":"Tarawa is one of the earliest ancestors of Whakatōhea.","historical_or_temporal_context":null,"relationship_scope":"tūpuna_of_iwi","source_references":["SRC-021","SRC-022"],"verification_status":"corroborated","dispute_status":"not_disputed"},
    {"relationship_id":"REL-021","subject_entity_id":"ENT-025","relationship_type":"whakapapa_relationship","object_entity_id":"ENT-001","relationship_context":"Tautūrangi arrived on the Nukutere waka and is an ancestor of Whakatōhea.","historical_or_temporal_context":null,"relationship_scope":"tūpuna_of_iwi","source_references":["SRC-021","SRC-022"],"verification_status":"corroborated","dispute_status":"not_disputed"},
    {"relationship_id":"REL-V2-003","subject_entity_id":"ENT-013","relationship_type":"marae_association","object_entity_id":"ENT-007","relationship_context":"Roimata marae is associated with Te Ūpokorehe.","historical_or_temporal_context":"Contemporary.","relationship_scope":"principal_hapū","source_references":["SRC-V2-026","SRC-V3-049"],"verification_status":"source_supported","dispute_status":"not_disputed"},
    {"relationship_id":"REL-V2-004","subject_entity_id":"ENT-014","relationship_type":"marae_association","object_entity_id":"ENT-007","relationship_context":"Kutarere marae is associated with Te Ūpokorehe.","historical_or_temporal_context":"Contemporary.","relationship_scope":"principal_hapū","source_references":["SRC-V2-026","SRC-V3-050"],"verification_status":"source_supported","dispute_status":"not_disputed"},
    {"relationship_id":"REL-V2-005","subject_entity_id":"ENT-015","relationship_type":"marae_association","object_entity_id":"ENT-007","relationship_context":"Maromahue marae is associated with Te Ūpokorehe.","historical_or_temporal_context":"Contemporary.","relationship_scope":"principal_hapū","source_references":["SRC-V2-026","SRC-018","SRC-V3-051"],"verification_status":"corroborated","dispute_status":"not_disputed"},
    {"relationship_id":"REL-V2-006","subject_entity_id":"ENT-013","relationship_type":"geographic_relationship","object_entity_id":"ENT-V2-044","relationship_context":"Hiwarau is the maunga associated with Roimata marae.","historical_or_temporal_context":"Contemporary ancestral association.","relationship_scope":"marae_maunga","source_references":["SRC-V2-026","SRC-V3-049"],"verification_status":"source_supported","dispute_status":"not_disputed"},
    {"relationship_id":"REL-V2-007","subject_entity_id":"ENT-014","relationship_type":"geographic_relationship","object_entity_id":"ENT-V2-045","relationship_context":"Tirotirowhitu is the maunga associated with Kutarere marae.","historical_or_temporal_context":"Contemporary ancestral association.","relationship_scope":"marae_maunga","source_references":["SRC-V2-026","SRC-V3-050"],"verification_status":"source_supported","dispute_status":"not_disputed"},
    {"relationship_id":"REL-V2-008","subject_entity_id":"ENT-015","relationship_type":"geographic_relationship","object_entity_id":"ENT-V2-046","relationship_context":"Pukenui-o-raho is the maunga associated with Maromahue marae.","historical_or_temporal_context":"Contemporary ancestral association.","relationship_scope":"marae_maunga","source_references":["SRC-V2-026","SRC-V3-051"],"verification_status":"source_supported","dispute_status":"not_disputed"},
    {"relationship_id":"REL-V2-009","subject_entity_id":"ENT-008","relationship_type":"geographic_relationship","object_entity_id":"ENT-028","relationship_context":"Mākeo is the maunga associated with Ōmarumutu marae and Ngāti Rua in pepeha.","historical_or_temporal_context":"Contemporary and historical pepeha.","relationship_scope":"marae_maunga","source_references":["SRC-V2-026","SRC-024","SRC-V3-044"],"verification_status":"corroborated","dispute_status":"not_disputed"},
    {"relationship_id":"REL-V2-010","subject_entity_id":"ENT-029","relationship_type":"geographic_relationship","object_entity_id":"ENT-003","relationship_context":"Tarakeha is recorded as the maunga for Ngāi Tamahaua.","historical_or_temporal_context":null,"relationship_scope":"hapū_maunga","source_references":["SRC-015"],"verification_status":"source_identified","dispute_status":"not_disputed"},
    {"relationship_id":"REL-V2-011","subject_entity_id":"ENT-V2-052","relationship_type":"geographic_relationship","object_entity_id":"ENT-005","relationship_context":"Maungarangi is recorded as the maunga for Ngāti Ngāhere.","historical_or_temporal_context":null,"relationship_scope":"hapū_maunga","source_references":["SRC-015"],"verification_status":"source_identified","dispute_status":"not_disputed"},
    {"relationship_id":"REL-V2-012","subject_entity_id":"ENT-013","relationship_type":"geographic_relationship","object_entity_id":"ENT-V2-047","relationship_context":"Te Karaka is the awa associated with Roimata marae.","historical_or_temporal_context":"Contemporary ancestral association.","relationship_scope":"marae_awa","source_references":["SRC-V2-026","SRC-V3-049"],"verification_status":"source_supported","dispute_status":"not_disputed"},
    {"relationship_id":"REL-V2-013","subject_entity_id":"ENT-013","relationship_type":"geographic_relationship","object_entity_id":"ENT-V2-049","relationship_context":"Tairongo is the moana associated with Roimata marae.","historical_or_temporal_context":"Contemporary ancestral association.","relationship_scope":"marae_moana","source_references":["SRC-V2-026","SRC-V3-049"],"verification_status":"source_supported","dispute_status":"not_disputed"},
    {"relationship_id":"REL-V2-014","subject_entity_id":"ENT-015","relationship_type":"geographic_relationship","object_entity_id":"ENT-033","relationship_context":"Waiotahe is the awa associated with Maromahue marae.","historical_or_temporal_context":"Contemporary ancestral association.","relationship_scope":"marae_awa","source_references":["SRC-V2-026","SRC-V3-051"],"verification_status":"source_supported","dispute_status":"not_disputed"},
    {"relationship_id":"REL-V2-015","subject_entity_id":"ENT-V2-050","relationship_type":"historical_interaction","object_entity_id":"ENT-001","relationship_context":"Te Tarata pā was attacked by Crown forces on 5 October 1865; Whakatōhea defended it.","historical_or_temporal_context":"5 October 1865.","relationship_scope":"battle_site","source_references":["SRC-V2-030"],"verification_status":"corroborated","dispute_status":"not_disputed"},
    {"relationship_id":"REL-024","subject_entity_id":"ENT-030","relationship_type":"geographic_relationship","object_entity_id":"ENT-004","relationship_context":"Waiaua River is associated with Ngāti Patumoana.","historical_or_temporal_context":null,"relationship_scope":"awa_hapū","source_references":["SRC-024"],"verification_status":"source_supported","dispute_status":"not_disputed"},
    {"relationship_id":"REL-025","subject_entity_id":"ENT-031","relationship_type":"geographic_relationship","object_entity_id":"ENT-006","relationship_context":"Waiōweka River is closely associated with Ngāti Ira hapū.","historical_or_temporal_context":null,"relationship_scope":"awa_hapū","source_references":["SRC-021"],"verification_status":"source_supported","dispute_status":"not_disputed"},
    {"relationship_id":"REL-026","subject_entity_id":"ENT-039","relationship_type":"governance_relationship","object_entity_id":"ENT-001","relationship_context":"Te Tāwharau o Te Whakatōhea Trust is the post-settlement governance entity for Whakatōhea.","historical_or_temporal_context":"2023–present.","relationship_scope":"PSGE","source_references":["SRC-017","SRC-V2-037"],"verification_status":"corroborated","dispute_status":"not_disputed"},
    {"relationship_id":"REL-027","subject_entity_id":"ENT-040","relationship_type":"statutory_relationship","object_entity_id":"ENT-001","relationship_context":"Te Tauwharau o te Whakatōhea is the mandated iwi organisation and iwi authority for RMA purposes.","historical_or_temporal_context":"Current.","relationship_scope":"iwi_authority","source_references":["SRC-017"],"verification_status":"source_supported","dispute_status":"not_disputed"},
    {"relationship_id":"REL-028","subject_entity_id":"ENT-041","relationship_type":"governance_relationship","object_entity_id":"ENT-039","relationship_context":"The Whakatōhea Māori Trust Board's assets, liabilities, functions and people transitioned into Te Tāwharau o Te Whakatōhea.","historical_or_temporal_context":"Transition completed 2024.","relationship_scope":"predecessor_successor","source_references":["SRC-017","SRC-V2-037"],"verification_status":"corroborated","dispute_status":"not_disputed"},
    {"relationship_id":"REL-V3-001","subject_entity_id":"ENT-008","relationship_type":"geographic_relationship","object_entity_id":"ENT-030","relationship_context":"Ōmarumutu Marae records Waiaua as its awa.","historical_or_temporal_context":"Current marae profile information, except Te Pahi location attributed to the settlement schedule.","relationship_scope":"marae_awa","source_references":["SRC-V3-044","SRC-V3-052"],"verification_status":"source_supported","dispute_status":"not_disputed"},
    {"relationship_id":"REL-V3-002","subject_entity_id":"ENT-009","relationship_type":"geographic_relationship","object_entity_id":"ENT-029","relationship_context":"Ōpape Marae records Tarakeha as its maunga.","historical_or_temporal_context":"Current marae profile information, except Te Pahi location attributed to the settlement schedule.","relationship_scope":"marae_maunga","source_references":["SRC-V3-045"],"verification_status":"source_supported","dispute_status":"not_disputed"},
    {"relationship_id":"REL-V3-003","subject_entity_id":"ENT-009","relationship_type":"geographic_relationship","object_entity_id":"ENT-V3-067","relationship_context":"Ōpape Marae records Opepe as its awa.","historical_or_temporal_context":"Current marae profile information, except Te Pahi location attributed to the settlement schedule.","relationship_scope":"marae_awa","source_references":["SRC-V3-045"],"verification_status":"source_supported","dispute_status":"not_disputed"},
    {"relationship_id":"REL-V3-004","subject_entity_id":"ENT-010","relationship_type":"geographic_relationship","object_entity_id":"ENT-028","relationship_context":"Waiaua Marae records Mākeo as its maunga.","historical_or_temporal_context":"Current marae profile information, except Te Pahi location attributed to the settlement schedule.","relationship_scope":"marae_maunga","source_references":["SRC-V3-046","SRC-V3-052"],"verification_status":"source_supported","dispute_status":"not_disputed"},
    {"relationship_id":"REL-V3-005","subject_entity_id":"ENT-010","relationship_type":"geographic_relationship","object_entity_id":"ENT-030","relationship_context":"Waiaua Marae records Waiaua as its awa.","historical_or_temporal_context":"Current marae profile information, except Te Pahi location attributed to the settlement schedule.","relationship_scope":"marae_awa","source_references":["SRC-V3-046","SRC-V3-052"],"verification_status":"source_supported","dispute_status":"not_disputed"},
    {"relationship_id":"REL-V3-006","subject_entity_id":"ENT-011","relationship_type":"geographic_relationship","object_entity_id":"ENT-V2-052","relationship_context":"Terere Marae records Maungarangi as its maunga.","historical_or_temporal_context":"Current marae profile information, except Te Pahi location attributed to the settlement schedule.","relationship_scope":"marae_maunga","source_references":["SRC-V3-047"],"verification_status":"source_supported","dispute_status":"not_disputed"},
    {"relationship_id":"REL-V3-007","subject_entity_id":"ENT-011","relationship_type":"geographic_relationship","object_entity_id":"ENT-032","relationship_context":"Terere Marae records Ōtara as an awa.","historical_or_temporal_context":"Current marae profile information, except Te Pahi location attributed to the settlement schedule.","relationship_scope":"marae_awa","source_references":["SRC-V3-047"],"verification_status":"source_supported","dispute_status":"not_disputed"},
    {"relationship_id":"REL-V3-008","subject_entity_id":"ENT-011","relationship_type":"geographic_relationship","object_entity_id":"ENT-V3-068","relationship_context":"Terere Marae records Pakihi as an awa.","historical_or_temporal_context":"Current marae profile information, except Te Pahi location attributed to the settlement schedule.","relationship_scope":"marae_awa","source_references":["SRC-V3-047"],"verification_status":"source_supported","dispute_status":"not_disputed"},
    {"relationship_id":"REL-V3-009","subject_entity_id":"ENT-012","relationship_type":"geographic_relationship","object_entity_id":"ENT-V3-069","relationship_context":"Ōpeke Marae records Mātiti as a maunga.","historical_or_temporal_context":"Current marae profile information, except Te Pahi location attributed to the settlement schedule.","relationship_scope":"marae_maunga","source_references":["SRC-V3-048"],"verification_status":"source_supported","dispute_status":"not_disputed"},
    {"relationship_id":"REL-V3-010","subject_entity_id":"ENT-012","relationship_type":"geographic_relationship","object_entity_id":"ENT-V3-070","relationship_context":"Ōpeke Marae records Ruahema as a maunga.","historical_or_temporal_context":"Current marae profile information, except Te Pahi location attributed to the settlement schedule.","relationship_scope":"marae_maunga","source_references":["SRC-V3-048"],"verification_status":"source_supported","dispute_status":"not_disputed"},
    {"relationship_id":"REL-V3-011","subject_entity_id":"ENT-012","relationship_type":"geographic_relationship","object_entity_id":"ENT-031","relationship_context":"Ōpeke Marae records Te Awa a Tamatea, also called Waioweka, as its awa.","historical_or_temporal_context":"Current marae profile information, except Te Pahi location attributed to the settlement schedule.","relationship_scope":"marae_awa","source_references":["SRC-V3-048"],"verification_status":"source_supported","dispute_status":"not_disputed"},
    {"relationship_id":"REL-V3-012","subject_entity_id":"ENT-014","relationship_type":"geographic_relationship","object_entity_id":"ENT-V3-071","relationship_context":"Kutarere Marae records the Kutarere awa as an ancestral connection.","historical_or_temporal_context":"Current marae profile information, except Te Pahi location attributed to the settlement schedule.","relationship_scope":"marae_awa","source_references":["SRC-V3-050"],"verification_status":"source_supported","dispute_status":"not_disputed"},
    {"relationship_id":"REL-V3-013","subject_entity_id":"ENT-V3-057","relationship_type":"geographic_relationship","object_entity_id":"ENT-030","relationship_context":"Te Pahi was situated at the confluence of the Waiaua River and Te Māpara stream.","historical_or_temporal_context":"Current marae profile information, except Te Pahi location attributed to the settlement schedule.","relationship_scope":"pā_location_confluence","source_references":["SRC-V3-052"],"verification_status":"source_supported","dispute_status":"not_disputed"},
    {"relationship_id":"REL-V3-014","subject_entity_id":"ENT-V3-057","relationship_type":"geographic_relationship","object_entity_id":"ENT-V3-066","relationship_context":"Te Pahi was situated at the confluence of the Waiaua River and Te Māpara stream.","historical_or_temporal_context":"Current marae profile information, except Te Pahi location attributed to the settlement schedule.","relationship_scope":"pā_location_confluence","source_references":["SRC-V3-052"],"verification_status":"source_supported","dispute_status":"not_disputed"},
    {"relationship_id":"REL-V3-015","subject_entity_id":"ENT-V3-058","relationship_type":"wharekai_of_marae","object_entity_id":"ENT-008","relationship_context":"Hine-i-Kauia is the wharekai at Ōmarumutu Marae.","historical_or_temporal_context":"Current marae profile information, except Te Pahi location attributed to the settlement schedule.","relationship_scope":"marae_building","source_references":["SRC-V3-044","SRC-V3-052"],"verification_status":"source_supported","dispute_status":"not_disputed"},
    {"relationship_id":"REL-V3-016","subject_entity_id":"ENT-V3-059","relationship_type":"wharekai_of_marae","object_entity_id":"ENT-009","relationship_context":"Tapairu is the wharekai at Ōpape Marae.","historical_or_temporal_context":"Current marae profile information, except Te Pahi location attributed to the settlement schedule.","relationship_scope":"marae_building","source_references":["SRC-V3-045"],"verification_status":"source_supported","dispute_status":"not_disputed"},
    {"relationship_id":"REL-V3-017","subject_entity_id":"ENT-V3-060","relationship_type":"wharekai_of_marae","object_entity_id":"ENT-010","relationship_context":"Te Puritanga is the wharekai at Waiaua Marae.","historical_or_temporal_context":"Current marae profile information, except Te Pahi location attributed to the settlement schedule.","relationship_scope":"marae_building","source_references":["SRC-V3-046","SRC-V3-052"],"verification_status":"source_supported","dispute_status":"not_disputed"},
    {"relationship_id":"REL-V3-018","subject_entity_id":"ENT-V3-061","relationship_type":"wharekai_of_marae","object_entity_id":"ENT-011","relationship_context":"Whiripare is the wharekai at Terere Marae.","historical_or_temporal_context":"Current marae profile information, except Te Pahi location attributed to the settlement schedule.","relationship_scope":"marae_building","source_references":["SRC-V3-047"],"verification_status":"source_supported","dispute_status":"not_disputed"},
    {"relationship_id":"REL-V3-019","subject_entity_id":"ENT-V3-062","relationship_type":"wharekai_of_marae","object_entity_id":"ENT-012","relationship_context":"Te Kurapare is the wharekai at Ōpeke Marae.","historical_or_temporal_context":"Current marae profile information, except Te Pahi location attributed to the settlement schedule.","relationship_scope":"marae_building","source_references":["SRC-V3-048"],"verification_status":"source_supported","dispute_status":"not_disputed"},
    {"relationship_id":"REL-V3-020","subject_entity_id":"ENT-V3-063","relationship_type":"wharekai_of_marae","object_entity_id":"ENT-013","relationship_context":"Umu Tao Noa a Tairongo is the wharekai at Roimata Marae; this is the locally supplied preferred spelling.","historical_or_temporal_context":"Current marae profile information, except Te Pahi location attributed to the settlement schedule.","relationship_scope":"marae_building","source_references":["SRC-V3-049","SRC-V3-053"],"verification_status":"source_supported","dispute_status":"not_disputed"},
    {"relationship_id":"REL-V3-021","subject_entity_id":"ENT-V3-064","relationship_type":"wharekai_of_marae","object_entity_id":"ENT-014","relationship_context":"Ani-i-waho is the wharekai at Kutarere Marae.","historical_or_temporal_context":"Current marae profile information, except Te Pahi location attributed to the settlement schedule.","relationship_scope":"marae_building","source_references":["SRC-V3-050"],"verification_status":"source_supported","dispute_status":"not_disputed"},
    {"relationship_id":"REL-V3-022","subject_entity_id":"ENT-V3-065","relationship_type":"wharekai_of_marae","object_entity_id":"ENT-015","relationship_context":"Pouwharekura is the wharekai at Maromahue Marae.","historical_or_temporal_context":"Current marae profile information, except Te Pahi location attributed to the settlement schedule.","relationship_scope":"marae_building","source_references":["SRC-V3-051"],"verification_status":"source_supported","dispute_status":"not_disputed"}
  ]
}
```

### `assertions_v3.json`

```json
{
  "version": "3.1",
  "generated": "2026-12-04",
  "assertions": [
    {"assertion_id":"AST-001","subject_entity_id":"ENT-001","field_or_relationship":"contemporary_hapū_list","source_specific_statement":"There are six recognised hapū of Whakatōhea: Ngāti Rua, Ngāi Tamahaua, Ngāti Patumoana, Ngāti Ngāhere, Ngāti Ira, and Upokorehe.","source_id":"SRC-001","evidence_location":"Section 4.1","claimant_or_perspective":"Waitangi Tribunal","temporal_context":"Contemporary (as at 2022)","geographic_scope":"Whakatōhea rohe","verification_status":"corroborated","dispute_status":"Inclusion of Te Ūpokorehe is disputed (see AST-V2-003)."},
    {"assertion_id":"AST-002","subject_entity_id":"ENT-001","field_or_relationship":"contemporary_hapū_list","source_specific_statement":"Whakatōhea comprises six hapū: Ngāi Tamahaua, Ngāti Ira, Ngāti Ngahere, Ngāti Patumoana, Ngāti Ruatākena, and Ūpokorehe.","source_id":"SRC-004","evidence_location":null,"claimant_or_perspective":"New Zealand Parliament (Dana Kirkpatrick)","temporal_context":"2024","geographic_scope":"Whakatōhea rohe","verification_status":"source_supported","dispute_status":"Inclusion of Te Ūpokorehe is disputed."},
    {"assertion_id":"AST-003","subject_entity_id":"ENT-001","field_or_relationship":"marae_list","source_specific_statement":"The following eight marae are active and functional: Ōmarumutu, Ōpape, Waiaua, Terere, Opeke, Roimata, Kutarere, and Maromahue.","source_id":"SRC-003","evidence_location":"Sections 4.1, 4.2","claimant_or_perspective":"Waitangi Tribunal","temporal_context":"2022–present","geographic_scope":"Whakatōhea rohe","verification_status":"corroborated","dispute_status":"not_disputed"},
    {"assertion_id":"AST-004","subject_entity_id":"ENT-008","field_or_relationship":"marae_buildings","source_specific_statement":"Māori Maps identifies Tūtāmure as Ōmarumutu’s wharenui and Hine-i-Kauia as its wharekai.","source_id":"SRC-V3-044","evidence_location":"Marae profile description and key information","claimant_or_perspective":"Māori Maps","temporal_context":"Current profile","geographic_scope":"Ōmarumutu","verification_status":"source_supported","dispute_status":"not_disputed"},
    {"assertion_id":"AST-005","subject_entity_id":"ENT-010","field_or_relationship":"wharenui","source_specific_statement":"Māori Maps identifies Ruamoko as Waiaua Marae’s wharenui and states it opened in 1899.","source_id":"SRC-V3-046","evidence_location":"Marae profile description","claimant_or_perspective":"Māori Maps","temporal_context":"1899–present","geographic_scope":"Waiaua","verification_status":"source_supported","dispute_status":"not_disputed"},
    {"assertion_id":"AST-006","subject_entity_id":"ENT-015","field_or_relationship":"wharenui","source_specific_statement":"The present wharenui at Maromahue, Te Poho o Kahungunu, was built in 1916. Known builders were Kohiti, Hortiu, Rewiata, and Tikoko Haunui Tamaiti.","source_id":"SRC-018","evidence_location":"Maromahue marae","claimant_or_perspective":"Māori Maps","temporal_context":"1916–present","geographic_scope":"Maromahue","verification_status":"source_supported","dispute_status":"not_disputed"},
    {"assertion_id":"AST-007","subject_entity_id":"ENT-026","field_or_relationship":"whakapapa","source_specific_statement":"Muriwai arrived on the Mataatua waka. Her famous words 'kia tū whakatāne au i ahau' gave Whakatāne its name.","source_id":"SRC-006","evidence_location":"Sections 3.1.1–3.1.7","claimant_or_perspective":"Waitangi Tribunal","temporal_context":null,"geographic_scope":"Whakatāne; Ōpōtiki","verification_status":"corroborated","dispute_status":"not_disputed"},
    {"assertion_id":"AST-008","subject_entity_id":"ENT-027","field_or_relationship":"whakapapa","source_specific_statement":"The union between Tūtāmure and Hineīkauia laid the foundation for the iwi of Whakatōhea on the mana whenua of Te Panenehu and the mana ariki of the Mātaatua waka.","source_id":"SRC-006","evidence_location":"Sections 3.1.1–3.1.7","claimant_or_perspective":"Waitangi Tribunal","temporal_context":null,"geographic_scope":"Whakatōhea","verification_status":"corroborated","dispute_status":"not_disputed"},
    {"assertion_id":"AST-012","subject_entity_id":"ENT-029","field_or_relationship":"maunga_association","source_specific_statement":"Ko Tarakeha te maunga (Tarakeha is the mountain) for Ngāi Tama.","source_id":"SRC-024","evidence_location":"Sections 3.7.4, 3.7.5","claimant_or_perspective":"Waitangi Tribunal","temporal_context":null,"geographic_scope":"Ōpape / Awaawakino","verification_status":"source_supported","dispute_status":"not_disputed"},
    {"assertion_id":"AST-014","subject_entity_id":"ENT-001","field_or_relationship":"population","source_specific_statement":"Whakatōhea has over 16,000 members (2024 parliamentary statement).","source_id":"SRC-004","evidence_location":null,"claimant_or_perspective":"New Zealand Parliament","temporal_context":"2024","geographic_scope":"Whakatōhea","verification_status":"source_supported","dispute_status":"not_disputed"},
    {"assertion_id":"AST-015","subject_entity_id":"ENT-001","field_or_relationship":"population","source_specific_statement":"Population: Census 2013: 12,177.","source_id":"SRC-008","evidence_location":null,"claimant_or_perspective":"Te Puni Kōkiri","temporal_context":"2013","geographic_scope":"Whakatōhea","verification_status":"source_supported","dispute_status":"not_disputed"},
    {"assertion_id":"AST-V2-001","subject_entity_id":"ENT-001","field_or_relationship":"rohe_description","source_specific_statement":"Whakatōhea exercised mana over a 35-km stretch of coastline from Ōhiwa Harbour to Ōpape. The western boundary is Maraetōtara at Ōhope; the eastern boundary is Tarakeha. The coastal boundaries run inland, south-east through mountainous country, joining just south of Matawai.","source_id":"SRC-005","evidence_location":"Lands and resources","claimant_or_perspective":"Te Ara (Ranginui Walker)","temporal_context":"Pre-1865 customary rohe","geographic_scope":"Whakatōhea rohe","verification_status":"source_supported","dispute_status":"This is one of several rohe descriptions; see AST-V2-002."},
    {"assertion_id":"AST-V2-002","subject_entity_id":"ENT-001","field_or_relationship":"rohe_description","source_specific_statement":"The ancestral land rohe of Whakatōhea, according to evidence given at Ōpōtiki on 14 July 1920, commences at Pakihi, follows the coast to Waiōtahe, Ōhiwa, inland through Puhikoko and Mapouriki, then south to Maungapōhatu and Maungatapere, the Mōtū River, and back along the coast to Pakihi.","source_id":"SRC-008","evidence_location":"Rohe description","claimant_or_perspective":"Te Hoera Horokai and Heremia Hoera (1920 evidence)","temporal_context":"1920","geographic_scope":"Whakatōhea customary rohe","verification_status":"source_recorded_unverified","dispute_status":"Differs in detail from AST-V2-001."},
    {"assertion_id":"AST-V2-003","subject_entity_id":"ENT-007","field_or_relationship":"status","source_specific_statement":"The Supreme Court in 2025 declined to rule on whether Ūpokorehe are a hapū or an iwi. The pūkenga adopted a poutarāwhare comprising Te Whakatōhea and Ūpokorehe but did not purport to determine the question.","source_id":"SRC-V2-027","evidence_location":"Paragraphs [313]–[314]","claimant_or_perspective":"Supreme Court of New Zealand","temporal_context":"2025","geographic_scope":"Ōhiwa / takutai moana","verification_status":"corroborated","dispute_status":"Status unresolved."},
    {"assertion_id":"AST-V2-004","subject_entity_id":"ENT-001","field_or_relationship":"historical_hapū_number","source_specific_statement":"There were historically a great number of hapū other than the seven named by Special Commissioner Wilson and the six recognised in the constitution of the Whakatōhea Māori Trust Board. Tracy Hillier referred to there having been 26 hapū.","source_id":"SRC-V2-029","evidence_location":"Paragraph 60","claimant_or_perspective":"Waitangi Tribunal","temporal_context":"19th century and contemporary","geographic_scope":"Whakatōhea","verification_status":"source_supported","dispute_status":"The six-hapū structure is a contemporary administrative and settlement grouping, not an original or exhaustive list."},
    {"assertion_id":"AST-V2-005","subject_entity_id":"ENT-028","field_or_relationship":"maunga_association","source_specific_statement":"Mākeo became the mountain for all hapū of the iwi following raupatu, as it was the central geographical feature.","source_id":"SRC-024","evidence_location":"Sections 3.7.4, 3.7.5","claimant_or_perspective":"Waitangi Tribunal","temporal_context":"Post-1865","geographic_scope":"Whakatōhea","verification_status":"source_supported","dispute_status":"Broad iwi-level statement; not treated as blanket customary relationship for every hapū. Specific associations recorded separately."},
    {"assertion_id":"AST-V2-006","subject_entity_id":"ENT-008","field_or_relationship":"maunga_association","source_specific_statement":"The marae connects ancestrally to the maunga Mākeo.","source_id":"SRC-V2-026","evidence_location":"Coastal Marae and Associated Groups","claimant_or_perspective":"Waitangi Tribunal document","temporal_context":"Contemporary","geographic_scope":"Ōmarumutu","verification_status":"source_supported","dispute_status":"not_disputed"},
    {"assertion_id":"AST-V2-007","subject_entity_id":"ENT-010","field_or_relationship":"maunga_association","source_specific_statement":"Mākeo is the mountain for Waiaua and Ngāti Patumoana in pepeha.","source_id":"SRC-V2-026","evidence_location":"Pepeha quoted in document","claimant_or_perspective":"Whakatōhea source","temporal_context":"Contemporary","geographic_scope":"Waiaua","verification_status":"source_supported","dispute_status":"not_disputed"},
    {"assertion_id":"AST-V2-008","subject_entity_id":"ENT-V2-050","field_or_relationship":"battle","source_specific_statement":"On 5 October 1865, a Crown force of 304 men surrounded Te Tarata Pā. Approximately 35 Whakatōhea warriors were killed and up to 40 more wounded. The dead were buried in the pā's trenches.","source_id":"SRC-V2-030","evidence_location":"Paragraphs 86–88","claimant_or_perspective":"Waitangi Tribunal","temporal_context":"5 October 1865","geographic_scope":"Ōpōtiki","verification_status":"corroborated","dispute_status":"Casualty figures vary by source."},
    {"assertion_id":"AST-V2-009","subject_entity_id":"ENT-001","field_or_relationship":"1996_deed","source_specific_statement":"A deed of settlement between Whakatōhea and the Crown was signed on 1 October 1996. It was not ratified by registered members and was terminated by the Crown in 1998.","source_id":"SRC-V2-033","evidence_location":"Pages 22–26","claimant_or_perspective":"Waitangi Tribunal","temporal_context":"1996–1998","geographic_scope":"Whakatōhea","verification_status":"corroborated","dispute_status":"not_disputed"},
    {"assertion_id":"AST-V2-010","subject_entity_id":"ENT-001","field_or_relationship":"2023_deed","source_specific_statement":"The Deed of Settlement was signed on 27 May 2023. It settles all historical Treaty claims arising from Crown acts and omissions prior to 21 September 1992. The package includes $100 million financial and commercial redress, cultural redress vesting 33 sites of significance, and natural resource arrangements.","source_id":"SRC-V2-043","evidence_location":"Deed summary","claimant_or_perspective":"Te Tari Whakatau / Crown","temporal_context":"2023","geographic_scope":"Whakatōhea","verification_status":"corroborated","dispute_status":"not_disputed"},
    {"assertion_id":"AST-V2-011","subject_entity_id":"ENT-001","field_or_relationship":"2024_act","source_specific_statement":"The Whakatōhea Claims Settlement Act 2024 gives effect to the deed. It establishes the Whakatōhea Kaitiaki Forum and provides for governance reorganisation. The settlement includes reservation of 5,000 hectares of marine space for aquaculture and $100 million redress.","source_id":"SRC-V2-036","evidence_location":"Beehive media release","claimant_or_perspective":"New Zealand Government","temporal_context":"2024","geographic_scope":"Whakatōhea","verification_status":"corroborated","dispute_status":"not_disputed"},
    {"assertion_id":"AST-V2-012","subject_entity_id":"ENT-041","field_or_relationship":"establishment","source_specific_statement":"The Whakatōhea Māori Trust Board was established in 1952 under the Maori Purposes Act 1949 (Section 26). The inaugural meeting was held at Te Rere on 26 March 1950, with 12 members elected, two to represent each of the six hapū.","source_id":"SRC-V2-038","evidence_location":"Sections 10.1 and 10.3","claimant_or_perspective":"Waitangi Tribunal","temporal_context":"1949–1952","geographic_scope":"Whakatōhea","verification_status":"corroborated","dispute_status":"not_disputed"},
    {"assertion_id":"AST-V2-013","subject_entity_id":"ENT-007","field_or_relationship":"marae_associations","source_specific_statement":"Te Ūpokorehe are associated with five marae: Turangapikitoi, Rongopopoia, Maromahue (also known as Waiotae), Kutarere and Roimata. Only Maromahue, Kutarere and Roimata are still in use today.","source_id":"SRC-V2-039","evidence_location":"Section on Te Upokorehe","claimant_or_perspective":"Waitangi Tribunal document","temporal_context":"Contemporary","geographic_scope":"Ōhiwa / Waiotahe","verification_status":"source_supported","dispute_status":"not_disputed"},
    {"assertion_id":"AST-V2-014","subject_entity_id":"ENT-034","field_or_relationship":"kaitiakitanga","source_specific_statement":"Te Ūpokorehe submitted that they have the mana in relation to Ōhiwa, based on the exercise of kaitiakitanga day in and day out, historically and currently. Other applicants acknowledged the special position of Te Ūpokorehe within Ōhiwa but did not accept exclusive rights.","source_id":"SRC-V2-027","evidence_location":"Paragraphs [183]–[185]","claimant_or_perspective":"Te Ūpokorehe / Supreme Court","temporal_context":"2025","geographic_scope":"Ōhiwa Harbour","verification_status":"disputed","dispute_status":"Exclusivity disputed by other hapū."},
    {"assertion_id":"AST-V3-001","subject_entity_id":"ENT-V3-057","field_or_relationship":"location_and_association","source_specific_statement":"Te Pahi was a fortified pā of Ngāti Ngāhere situated at the confluence of the Waiaua River and Te Māpara stream.","source_id":"SRC-V3-052","evidence_location":"PDF p. 8, Waiaua statement of association","claimant_or_perspective":"Whakatōhea settlement schedule","temporal_context":"Historical site; date not specified in this passage","geographic_scope":"Waiaua River–Te Māpara confluence","verification_status":"source_supported","dispute_status":"not_disputed"},
    {"assertion_id":"AST-V3-002","subject_entity_id":"ENT-V3-063","field_or_relationship":"preferred_display_spelling","source_specific_statement":"The local reviewer requests “Umu Tao Noa a Tairongo” as the preferred display spelling for the Roimata wharekai. Māori Maps’ profile spelling, “Te Umutao Noa a Tairongo”, is retained as a source variant.","source_id":"SRC-V3-053","evidence_location":"User-provided correction in this review","claimant_or_perspective":"Local reviewer","temporal_context":"Current preferred display form","geographic_scope":"Roimata Marae","verification_status":"community_supplied_preferred_spelling","dispute_status":"source_spelling_retained"}
  ]
}
```

### `name_variants_v3.json`

```json
{
  "version": "3.1",
  "generated": "2026-12-04",
  "name_variants": [
    {"variant_id":"NV-001","associated_entity_id":"ENT-002","recorded_name":"Ngāti Ruatākena","variant_type":"contemporary_equivalent","historical_context":"Used in 2024 parliamentary statement and Te Ara. Descended from Ruatakena.","source_id":"SRC-004"},
    {"variant_id":"NV-002","associated_entity_id":"ENT-003","recorded_name":"Ngāi Tama","variant_type":"abbreviation","historical_context":"Abbreviated form of Ngāi Tamahaua.","source_id":"SRC-014"},
    {"variant_id":"NV-003","associated_entity_id":"ENT-004","recorded_name":"Ngāti Patu","variant_type":"source_listed_short_form","historical_context":"Māori Maps lists the Waiaua hapū as “Ngāti Patumoana (Ngāti Patu)”. This short form is scoped to this Whakatōhea hapū; a same or similar name elsewhere does not establish shared identity or affiliation.","source_id":"SRC-V3-046"},
    {"variant_id":"NV-004","associated_entity_id":"ENT-007","recorded_name":"Te Ūpokorehe","variant_type":"orthographic_variant","historical_context":"Used in 2024 parliamentary statement and Te Ara. Also written Upokorehe.","source_id":"SRC-004"},
    {"variant_id":"NV-005","associated_entity_id":"ENT-011","recorded_name":"Terere","variant_type":"orthographic_variant","historical_context":"Te Kāhui Māngai records the form Terere. The user confirms Terere and Te Rere refer to the same marae; Māori Maps uses Terere and its address is on Te Rere Pā Road.","source_id":"SRC-014"},
    {"variant_id":"NV-006","associated_entity_id":"ENT-012","recorded_name":"Ōpekerau / Waioeka / Waioweka","variant_type":"alternative_name","historical_context":"Alternate names listed for Ōpeke Marae by Māori Maps.","source_id":"SRC-V3-048"},
    {"variant_id":"NV-007","associated_entity_id":"ENT-001","recorded_name":"Te Whakatōhea","variant_type":"orthographic_variant","historical_context":"Commonly used with the definite article 'Te'.","source_id":"SRC-005"},
    {"variant_id":"NV-V2-001","associated_entity_id":"ENT-027","recorded_name":"Tutamure","variant_type":"historical_spelling","historical_context":"Used in some Waitangi Tribunal documents without macrons.","source_id":"SRC-006"},
    {"variant_id":"NV-V2-002","associated_entity_id":"ENT-V2-045","recorded_name":"Tirotirowhetu","variant_type":"orthographic_variant","historical_context":"Used in Waitangi Tribunal evidence; likely same maunga as Tirotirowhitu.","source_id":"SRC-V2-039"},
    {"variant_id":"NV-V2-003","associated_entity_id":"ENT-V2-051","recorded_name":"Ngāti Muriwai-a-Rua","variant_type":"historical_name","historical_context":"Refers to the group before the 1870s split referred to in evidence.","source_id":"SRC-V2-042"},
    {"variant_id":"NV-V2-004","associated_entity_id":"ENT-V2-050","recorded_name":"Te Tarata Pā","variant_type":"full_form","historical_context":"Full name of the pā attacked in October 1865.","source_id":"SRC-V2-030"},
    {"variant_id":"NV-V3-001","associated_entity_id":"ENT-011","recorded_name":"Te Rere","variant_type":"locally_confirmed_name_variant","historical_context":"The user confirms Te Rere and Terere are names for the same marae. Māori Maps lists the marae as Terere and gives its address as Te Rere Pā Road.","source_id":"SRC-V3-053"},
    {"variant_id":"NV-V3-002","associated_entity_id":"ENT-V3-063","recorded_name":"Te Umutao Noa a Tairongo","variant_type":"source_spelling","historical_context":"Māori Maps displays this spelling for Roimata Marae’s wharekai; the locally supplied preferred display spelling is Umu Tao Noa a Tairongo.","source_id":"SRC-V3-049"},
    {"variant_id":"NV-V3-003","associated_entity_id":"ENT-031","recorded_name":"Te Awa a Tamatea","variant_type":"alternative_name","historical_context":"Māori Maps’ Ōpeke profile names the awa Te Awa a Tamatea and says it is also Waioweka; retain source wording alongside the existing Waiōweka River record.","source_id":"SRC-V3-048"},
    {"variant_id":"NV-V3-004","associated_entity_id":"ENT-031","recorded_name":"Waioweka","variant_type":"source_spelling","historical_context":"Macronless form used in the Ōpeke Marae profile for the awa also identified there as Te Awa a Tamatea.","source_id":"SRC-V3-048"},
    {"variant_id":"NV-V3-005","associated_entity_id":"ENT-023","recorded_name":"Te Poho o Kahungunui","variant_type":"source_spelling_conflict","historical_context":"Maromahue’s Māori Maps profile uses “Te Poho o Kahungunui” in the prose and “Te Poho o Kahungunu” in key information; preserve both as profile forms pending local confirmation.","source_id":"SRC-V3-051"},
    {"variant_id":"NV-V3-006","associated_entity_id":"ENT-033","recorded_name":"Waiotahi","variant_type":"source_spelling_conflict","historical_context":"Maromahue’s Māori Maps profile calls the associated awa Waiotahe in prose and Waiotahi in key information. Preserve the discrepancy without treating the spellings as confirmed aliases.","source_id":"SRC-V3-051"},
    {"variant_id":"NV-V3-007","associated_entity_id":"ENT-011","recorded_name":"Terere Moari","variant_type":"profile_recorded_name","historical_context":"Māori Maps' profile prose calls the marae Terere and gives “Terere Moari” as a further form. Keep it attached to the Terere/Te Rere marae record, with the user's confirmation that Terere and Te Rere refer to the same marae.","source_id":"SRC-V3-047"},
    {"variant_id":"NV-V3-008","associated_entity_id":"ENT-002","recorded_name":"Ngāti Ruatākenga","variant_type":"source_recorded_full_name","historical_context":"Māori Maps lists Ōmarumutu’s principal hapū as Ngāti Ruatākenga (also known as Ngāti Rua). Retained alongside V3’s Ngāti Ruatākena form from other sources.","source_id":"SRC-V3-044"},
    {"variant_id":"NV-V3-009","associated_entity_id":"ENT-009","recorded_name":"Opape","variant_type":"source_spelling","historical_context":"Māori Maps profile spelling without macrons; V3 retains Ōpape as the display name.","source_id":"SRC-V3-045"}
  ]
}
```

### `events_v3.json`

```json
{
  "version": "3.0",
  "generated": "2026-12-03",
  "events": [
    {"event_id":"EVT-001","event_name":"Arrival of Nukutere waka","description":"The Nukutere waka arrived at Te Rangi, carrying the ancestor Tautūrangi, approximately 26 generations before 1900.","date_or_date_range":"c. 1250 AD (approximate)","associated_entity_ids":["ENT-025","ENT-001"],"source_references":["SRC-006","SRC-021"],"verification_status":"source_recorded_unverified"},
    {"event_id":"EVT-002","event_name":"Arrival of Mataatua waka","description":"The Mataatua waka arrived at Whakatāne, carrying the ancestress Muriwai.","date_or_date_range":"c. 14th century (approximate)","associated_entity_ids":["ENT-026","ENT-001"],"source_references":["SRC-006","SRC-021"],"verification_status":"source_recorded_unverified"},
    {"event_id":"EVT-003","event_name":"Battle of Maungakāhia","description":"Tūtāmure led an attack against Ngāti Kahungunu's pā at Maungakāhia to avenge the murder of his sister Tāneroa. His people became known as Te Panenehu ('the buried heads').","date_or_date_range":null,"associated_entity_ids":["ENT-027","ENT-001"],"source_references":["SRC-023"],"verification_status":"source_recorded_unverified"},
    {"event_id":"EVT-004","event_name":"Musket Wars","description":"Whakatōhea were devastated by the Musket Wars of the 1820s. The town of Ōpōtiki was deserted for a decade.","date_or_date_range":"1820s","associated_entity_ids":["ENT-001"],"source_references":["SRC-002"],"verification_status":"source_supported"},
    {"event_id":"EVT-006","event_name":"Crown invasion of Ōpōtiki and raupatu","description":"In 1865 the Crown invaded Ōpōtiki and waged war on Whakatōhea. Troops killed many members, including non-combatants, and destroyed homes, crops, livestock and taonga. Pākōwhai was bombarded by a warship. Approximately 144,000 acres of land were confiscated.","date_or_date_range":"1865–1866","associated_entity_ids":["ENT-001","ENT-035"],"source_references":["SRC-004","SRC-006"],"verification_status":"corroborated"},
    {"event_id":"EVT-008","event_name":"Establishment of Ōpape Native Reserve","description":"On 17 April 1866, the Crown set aside Ōpape as a reserve for 'surrendered rebels' of Whakatōhea. It was established on the traditional lands of Ngāti Rua but intended to serve all surrendered Whakatōhea.","date_or_date_range":"17 April 1866","associated_entity_ids":["ENT-001","ENT-002"],"source_references":["SRC-V2-032"],"verification_status":"corroborated"},
    {"event_id":"EVT-009","event_name":"Whakatōhea Māori Trust Board established","description":"The Whakatōhea Māori Trust Board was formally recognised when the tribe resolved to purchase J.G. Murray's farm on 1 October 1952.","date_or_date_range":"1 October 1952","associated_entity_ids":["ENT-041"],"source_references":["SRC-025"],"verification_status":"source_supported"},
    {"event_id":"EVT-010","event_name":"Whakatōhea Iwi claim lodged with Waitangi Tribunal","description":"Whakatōhea Iwi claim lodged with the Waitangi Tribunal in 1989 (WA 87).","date_or_date_range":"1989","associated_entity_ids":["ENT-001"],"source_references":["SRC-011"],"verification_status":"source_supported"},
    {"event_id":"EVT-011","event_name":"2023 Deed of Settlement signed","description":"The Deed of Settlement between Whakatōhea and the Crown was signed on 27 May 2023.","date_or_date_range":"27 May 2023","associated_entity_ids":["ENT-001","ENT-039"],"source_references":["SRC-V2-043"],"verification_status":"corroborated"},
    {"event_id":"EVT-012","event_name":"Whakatōhea Claims Settlement Act 2024","description":"The Act passed into law in 2024, giving effect to the deed. It includes $100 million redress, 33 cultural redress sites, and a 5,000-hectare marine aquaculture reservation.","date_or_date_range":"2024","associated_entity_ids":["ENT-001","ENT-039"],"source_references":["SRC-009","SRC-V2-036"],"verification_status":"corroborated"},
    {"event_id":"EVT-V2-001","event_name":"Killing of Carl Völkner","description":"Reverend Carl Sylvius Völkner was killed at Ōpōtiki on 2 March 1865. He was taken from the schooner Eclipse and held until his fate was decided. Mokomoko was accused and executed; he maintained his innocence.","date_or_date_range":"2 March 1865","associated_entity_ids":["ENT-001","ENT-V2-051"],"source_references":["SRC-V2-040","SRC-V2-041"],"verification_status":"corroborated","notes":"Responsibility is attributed differently across sources; Mokomoko's guilt is disputed."},
    {"event_id":"EVT-V2-002","event_name":"Battle of Te Tarata","description":"On 5 October 1865, a Crown force of 304 men surrounded Te Tarata Pā. After a siege, the defenders broke out. Approximately 35 Whakatōhea warriors were killed and up to 40 wounded. The pā was destroyed and the dead buried in its trenches.","date_or_date_range":"5 October 1865","associated_entity_ids":["ENT-V2-050","ENT-001"],"source_references":["SRC-V2-030","SRC-V2-031"],"verification_status":"corroborated","notes":"Casualty figures vary; see AST-V2-008."},
    {"event_id":"EVT-V2-003","event_name":"Sim Commission hearing at Ōpōtiki","description":"The Sim Commission (Royal Commission of Inquiry into Confiscated Native Lands and Other Grievances) sat in Ōpōtiki on 23–25 March 1927. It found the confiscation had been excessive but recommended only £300 per annum compensation.","date_or_date_range":"23–25 March 1927","associated_entity_ids":["ENT-001"],"source_references":["SRC-V2-034"],"verification_status":"source_supported","notes":"The detailed minutes of the hearing have been lost."},
    {"event_id":"EVT-V2-004","event_name":"1996 Deed of Settlement signed and terminated","description":"A deed of settlement between Whakatōhea and the Crown was signed on 1 October 1996. It was not ratified by registered members. The Crown terminated it in 1998.","date_or_date_range":"1996–1998","associated_entity_ids":["ENT-001","ENT-V2-054"],"source_references":["SRC-V2-033"],"verification_status":"corroborated"},
    {"event_id":"EVT-V2-005","event_name":"2017 Agreement in Principle","description":"An Agreement in Principle was signed in August 2017 between Whakatōhea and the Crown.","date_or_date_range":"August 2017","associated_entity_ids":["ENT-001"],"source_references":["SRC-V2-033"],"verification_status":"source_supported"}
  ]
}
```

### `sources_v3.json`

```json
{
  "version": "3.1",
  "generated": "2026-12-04",
  "sources": [
    {"source_id":"SRC-001","full_title":"Wai 1750, B040(a) – Ngā Hapū me Ngā Marae o Whakatōhea","author_or_organisation":"Waitangi Tribunal","publication_date":null,"source_type":"Waitangi Tribunal document","direct_url":"https://forms.justice.govt.nz/search/Documents/WT/wt_DOC_174924765/Wai 1750, B040(a).pdf","page_section_reference":"Section 4.1","access_date":"2026-12-03","relevant_information_supported":"Six recognised hapū; eight active marae.","source_classification":"tribunal_evidence","access_status":"accessible"},
    {"source_id":"SRC-002","full_title":"Story: Te Whakatōhea","author_or_organisation":"Ranginui Walker / Te Ara","publication_date":"2005-02-08 (updated 2017-03-01)","source_type":"Encyclopedia entry","direct_url":"https://teara.govt.nz/en/te-whakatohea","page_section_reference":"Story summary","access_date":"2026-12-03","relevant_information_supported":"Overview of iwi, ancestors, battles, Völkner, contemporary hapū.","source_classification":"secondary_academic","access_status":"accessible"},
    {"source_id":"SRC-003","full_title":"Wai 2662, A070(a) – Ngā Hapū me Ngā Marae o Whakatōhea","author_or_organisation":"Waitangi Tribunal","publication_date":null,"source_type":"Waitangi Tribunal document","direct_url":"https://forms.justice.govt.nz/search/Documents/WT/wt_DOC_130055701/Wai 2662, A070(a).pdf","page_section_reference":"Sections 4.1, 4.2","access_date":"2026-12-03","relevant_information_supported":"Six hapū; eight marae.","source_classification":"tribunal_evidence","access_status":"accessible"},
    {"source_id":"SRC-004","full_title":"Whakatōhea Claims Settlement Bill — Second Reading","author_or_organisation":"New Zealand Parliament (Dana Kirkpatrick)","publication_date":"2024-05-22","source_type":"Parliamentary Hansard","direct_url":"https://www.parliament.nz/en/pb/hansard-debates/rhr/combined/HansDeb_20240522_20240522_20","page_section_reference":null,"access_date":"2026-12-03","relevant_information_supported":"Six hapū; over 16,000 members; 1865 invasion; scorched earth; confiscation.","source_classification":"government_record","access_status":"accessible"},
    {"source_id":"SRC-005","full_title":"Te Whakatōhea – Lands and resources","author_or_organisation":"Ranginui Walker / Te Ara","publication_date":"2005-02-08 (updated 2017-03-01)","source_type":"Encyclopedia entry","direct_url":"https://teara.govt.nz/en/te-whakatohea/print","page_section_reference":"Lands and resources","access_date":"2026-12-03","relevant_information_supported":"Rohe boundaries; Ōhiwa Harbour; rivers; pā sites.","source_classification":"secondary_academic","access_status":"accessible"},
    {"source_id":"SRC-006","full_title":"Wai 2662, A069(a) – Whakapapa and Tūpuna","author_or_organisation":"Waitangi Tribunal","publication_date":null,"source_type":"Waitangi Tribunal document","direct_url":"https://forms.justice.govt.nz/search/Documents/WT/wt_DOC_206732070/Wai 2662, A069(a).pdf","page_section_reference":"Sections 3.1.1–3.1.7","access_date":"2026-12-03","relevant_information_supported":"Whakapapa of Tūtāmure and Muriwai; Nukutere and Mataatua waka.","source_classification":"tribunal_evidence","access_status":"accessible"},
    {"source_id":"SRC-007","full_title":"Story: Te Whakatōhea – Ancestors","author_or_organisation":"Ranginui Walker / Te Ara","publication_date":"2005-02-08 (updated 2017-03-01)","source_type":"Encyclopedia entry","direct_url":"https://teara.govt.nz/en/te-whakatohea/page-2","page_section_reference":"Ancestors","access_date":"2026-12-03","relevant_information_supported":"Tarawa, Tautūrangi, Muriwai, Tūtāmure.","source_classification":"secondary_academic","access_status":"accessible"},
    {"source_id":"SRC-008","full_title":"Whakatōhea – Rohe and Boundaries","author_or_organisation":"Te Kāhui Māngai / Te Puni Kōkiri","publication_date":"2025-11-24","source_type":"Government iwi directory","direct_url":"https://www.tkm.govt.nz/iwi/whakatohea","page_section_reference":"Rohe description","access_date":"2026-12-03","relevant_information_supported":"1920 rohe description; population; hapū/marae table.","source_classification":"government_record","access_status":"accessible"},
    {"source_id":"SRC-009","full_title":"Whakatōhea Claims Settlement Act 2024","author_or_organisation":"New Zealand Legislation","publication_date":"2024-06-04","source_type":"Act of Parliament","direct_url":"https://legislation.govt.nz","page_section_reference":null,"access_date":"2026-12-03","relevant_information_supported":"Crown acknowledgements; settlement provisions; Kaitiaki Forum.","source_classification":"legislation","access_status":"accessible"},
    {"source_id":"SRC-010","full_title":"Story: Te Whakatōhea – The killing of Carl Völkner","author_or_organisation":"Ranginui Walker / Te Ara","publication_date":"2005-02-08 (updated 2017-03-01)","source_type":"Encyclopedia entry","direct_url":"https://teara.govt.nz/en/te-whakatohea/page-3","page_section_reference":"The killing of Carl Völkner","access_date":"2026-12-03","relevant_information_supported":"Völkner incident; government retaliation; land confiscation.","source_classification":"secondary_academic","access_status":"accessible"},
    {"source_id":"SRC-011","full_title":"Whakatōhea Iwi claim lodged with the Waitangi Tribunal (WA 87)","author_or_organisation":"Waitangi Tribunal","publication_date":null,"source_type":"Waitangi Tribunal document","direct_url":"https://forms.justice.govt.nz","page_section_reference":null,"access_date":"2026-12-03","relevant_information_supported":"1989 claim; direct negotiations; hapū representation.","source_classification":"tribunal_evidence","access_status":"accessible"},
    {"source_id":"SRC-012","full_title":"Goldsmith, Paul; Tuiono, Teanau – Whakatōhea Claims Settlement Bill","author_or_organisation":"New Zealand Parliament","publication_date":"2024-05-28","source_type":"Parliamentary Hansard","direct_url":"https://www.parliament.nz","page_section_reference":null,"access_date":"2026-12-03","relevant_information_supported":"Confiscation of 144,000 acres; Ōpape Native Reserve; first petition 110 years ago.","source_classification":"government_record","access_status":"accessible"},
    {"source_id":"SRC-013","full_title":"Biography: Mokomoko","author_or_organisation":"Te Ara – the Encyclopedia of New Zealand","publication_date":null,"source_type":"Biography","direct_url":"https://teara.govt.nz","page_section_reference":null,"access_date":"2026-12-03","relevant_information_supported":"Völkner killed 2 March 1865; Mokomoko accused.","source_classification":"secondary_academic","access_status":"accessible"},
    {"source_id":"SRC-014","full_title":"Whakatōhea – Hapū, Marae, Wharenui and Location","author_or_organisation":"Te Kāhui Māngai / Te Puni Kōkiri","publication_date":"2025-11-24","source_type":"Government iwi directory","direct_url":"https://www.tkm.govt.nz/iwi/whakatohea","page_section_reference":"Hapū / Marae / Wharenui / Location table","access_date":"2026-12-03","relevant_information_supported":"Marae, wharenui, hapū affiliations, addresses.","source_classification":"government_record","access_status":"accessible"},
    {"source_id":"SRC-015","full_title":"Whakatōhea – Wikipedia","author_or_organisation":"Wikipedia contributors","publication_date":"2026-02-03 (revision)","source_type":"Encyclopedia (open source)","direct_url":"https://en.wikipedia.org/wiki/Whakatōhea","page_section_reference":"Hapū and marae table","access_date":"2026-12-03","relevant_information_supported":"Maunga, river, marae associations; used as discovery lead only.","source_classification":"general_reference_lead","access_status":"accessible"},
    {"source_id":"SRC-016","full_title":"Waiaua – Wikipedia","author_or_organisation":"Wikipedia contributors","publication_date":"2020-10-15","source_type":"Encyclopedia (open source)","direct_url":"https://en.wikipedia.org/wiki/Waiaua","page_section_reference":"Marae","access_date":"2026-12-03","relevant_information_supported":"Waiaua Marae, Ruamoko meeting house opened 1899.","source_classification":"general_reference_lead","access_status":"accessible"},
    {"source_id":"SRC-017","full_title":"Te Kāhui Māngai – Whakatōhea Representative Organisations","author_or_organisation":"Te Puni Kōkiri","publication_date":"2025-11-24","source_type":"Government iwi directory","direct_url":"https://www.tkm.govt.nz/iwi/whakatohea","page_section_reference":"Representative Organisations","access_date":"2026-12-03","relevant_information_supported":"PSGE, iwi authority, Te Upokorehe RMA team.","source_classification":"government_record","access_status":"accessible"},
    {"source_id":"SRC-018","full_title":"Maromahue – Māori Maps","author_or_organisation":"Te Potiki National Trust","publication_date":null,"source_type":"Māori Maps database","direct_url":"https://maorimaps.com","page_section_reference":"Maromahue marae","access_date":"2026-12-03","relevant_information_supported":"Wharenui Te Poho o Kahungunu; built 1916.","source_classification":"community_database","access_status":"accessible"},
    {"source_id":"SRC-019","full_title":"Waitangi Tribunal – Ōpape Native Reserve","author_or_organisation":"Waitangi Tribunal","publication_date":null,"source_type":"Waitangi Tribunal document","direct_url":"https://forms.justice.govt.nz","page_section_reference":"Paragraphs 164, 174","access_date":"2026-12-03","relevant_information_supported":"Ōpape Reserve created 1866; used to confine 'rebels'; Ngāti Rua ancestral land.","source_classification":"tribunal_evidence","access_status":"accessible"},
    {"source_id":"SRC-020","full_title":"Whakatōhea Digital Library – Upokorehe Collection","author_or_organisation":"Whakatōhea Māori Trust Board / University of Waikato","publication_date":null,"source_type":"Digital library","direct_url":"https://dl.whakatohea.co.nz","page_section_reference":"Browse collection","access_date":"2026-12-03","relevant_information_supported":"Hand-drawn maps; Maromahue Marae history; place names; Upokorehe history and culture.","source_classification":"iwi_publication","access_status":"restricted"},
    {"source_id":"SRC-021","full_title":"Whakatōhea – Pre-European History","author_or_organisation":"Wikipedia contributors","publication_date":"2026-02-03","source_type":"Encyclopedia (open source)","direct_url":"https://en.wikipedia.org/wiki/Whakatōhea","page_section_reference":"Pre-European history","access_date":"2026-12-03","relevant_information_supported":"Tarawa, Tautūrangi, Muriwai, Tūtāmure; waka; Maungakāhia battle.","source_classification":"general_reference_lead","access_status":"accessible"},
    {"source_id":"SRC-022","full_title":"Deed of Trust – Whakatōhea","author_or_organisation":"Te Arawhiti","publication_date":null,"source_type":"Crown–iwi deed","direct_url":"https://tearawhiti.govt.nz","page_section_reference":"Tīpuna section","access_date":"2026-12-03","relevant_information_supported":"Tūtāmure and Muriwai as tīpuna; Nukutere and Mataatua waka.","source_classification":"legal_document","access_status":"accessible"},
    {"source_id":"SRC-023","full_title":"Whakatōhea – Wikipedia (full article)","author_or_organisation":"Wikipedia contributors","publication_date":"2026-02-03","source_type":"Encyclopedia (open source)","direct_url":"https://en.wikipedia.org/wiki/Whakatōhea","page_section_reference":"Ancestors section","access_date":"2026-12-03","relevant_information_supported":"Tūtāmure's attack on Maungakāhia; Poutōtara pā; Omarumutu wharenui names.","source_classification":"general_reference_lead","access_status":"accessible"},
    {"source_id":"SRC-024","full_title":"Waitangi Tribunal – Maunga and Awa Associations","author_or_organisation":"Waitangi Tribunal","publication_date":null,"source_type":"Waitangi Tribunal document","direct_url":"https://forms.justice.govt.nz","page_section_reference":"Sections 3.7.4, 3.7.5","access_date":"2026-12-03","relevant_information_supported":"Mākeo as central mountain; Tarakeha for Ngāi Tama; Waiaua River for Ngāti Patumoana; Mākeo for all hapū post-raupatu.","source_classification":"tribunal_evidence","access_status":"accessible"},
    {"source_id":"SRC-025","full_title":"Whakatōhea Settlement – Whakatohea Iwi","author_or_organisation":"Te Tāwharau o Te Whakatōhea","publication_date":null,"source_type":"Iwi website","direct_url":"https://www.whakatohea.co.nz","page_section_reference":"Settlement and governance","access_date":"2026-12-03","relevant_information_supported":"Deed of Settlement 27 May 2023; PSGE Te Tāwharau o Te Whakatōhea; transition from Trust Board.","source_classification":"iwi_publication","access_status":"accessible"},
    {"source_id":"SRC-V2-026","full_title":"Wai 1750, A019 – Coastal Marae and Associated Groups","author_or_organisation":"Waitangi Tribunal","publication_date":null,"source_type":"Waitangi Tribunal document","direct_url":"https://forms.justice.govt.nz/search/Documents/WT/wt_DOC_177663726/Wai 1750, A019.pdf","page_section_reference":"Coastal Marae and Associated Groups","access_date":"2026-12-03","relevant_information_supported":"Marae associations with maunga, awa and moana for Roimata, Kutarere, Maromahue and Ōmarumutu.","source_classification":"tribunal_evidence","access_status":"accessible"},
    {"source_id":"SRC-V2-027","full_title":"Whakatōhea Kotahitanga Waka (Edwards) v Te Kāhui Takutai Moana O Ngā Whānau Me Ngā Hapū O Te Whakatōhea [2025] NZSC 104","author_or_organisation":"Supreme Court of New Zealand","publication_date":"2025-08-15","source_type":"Court decision","direct_url":"https://www.austlii.edu.au/cgi-bin/viewdoc/nz/cases/NZSC/2025/104.html","page_section_reference":"Paragraphs [183]–[314]","access_date":"2026-12-03","relevant_information_supported":"Te Ūpokorehe status; kaitiakitanga evidence; poutarāwhare.","source_classification":"court_decision","access_status":"accessible"},
    {"source_id":"SRC-V2-028","full_title":"Wai 1750, 3.3.004(c) – Hapū and whakapapa relationships","author_or_organisation":"Waitangi Tribunal","publication_date":null,"source_type":"Waitangi Tribunal document","direct_url":"https://forms.justice.govt.nz/search/Documents/WT/wt_DOC_176601796/Wai 1750, 3.3.004(c).pdf","page_section_reference":"Paragraphs (d), [308]–[314]","access_date":"2026-12-03","relevant_information_supported":"Hapū whakapapa; poutarāwhare; Te Ūpokorehe issue.","source_classification":"tribunal_evidence","access_status":"accessible"},
    {"source_id":"SRC-V2-029","full_title":"Wai 1750, A031(a) – Ngā Kōrero Tuku Ihi","author_or_organisation":"Waitangi Tribunal","publication_date":null,"source_type":"Waitangi Tribunal document","direct_url":"https://forms.justice.govt.nz/search/Documents/WT/wt_DOC_221930762/Wai 1750, A031(a).pdf","page_section_reference":"Paragraphs 59–60","access_date":"2026-12-03","relevant_information_supported":"Historical many hapū (26); contemporary five/six/seven; Ngāti Muriwai.","source_classification":"tribunal_evidence","access_status":"accessible"},
    {"source_id":"SRC-V2-030","full_title":"Wai 1750, B045 – Te Tarata battle narrative","author_or_organisation":"Waitangi Tribunal","publication_date":null,"source_type":"Waitangi Tribunal document","direct_url":"https://forms.justice.govt.nz/search/Documents/WT/wt_DOC_191397886/Wai 1750, B045.pdf","page_section_reference":"Paragraphs 86–88","access_date":"2026-12-03","relevant_information_supported":"Te Tarata battle date, casualties, destruction of pā.","source_classification":"tribunal_evidence","access_status":"accessible"},
    {"source_id":"SRC-V2-031","full_title":"160-year commemorations of Te Tarata told through the eyes of a Whakatōhea aunty","author_or_organisation":"RNZ","publication_date":"2025-10-06","source_type":"News article","direct_url":"https://www.rnz.co.nz/news/top/575143/160-year-commemorations-of-te-tarata-told-through-the-eyes-of-a-whakatohea-aunty","page_section_reference":null,"access_date":"2026-12-03","relevant_information_supported":"35 casualties and 35 wounded at Te Tarata; commemorations.","source_classification":"community_news","access_status":"accessible"},
    {"source_id":"SRC-V2-032","full_title":"Wai 1750, A033 – Ōpape Native Reserve","author_or_organisation":"Waitangi Tribunal","publication_date":null,"source_type":"Waitangi Tribunal document","direct_url":"https://forms.justice.govt.nz/search/Documents/WT/wt_DOC_208850878/Wai 1750, A033.pdf","page_section_reference":"Paragraphs 1149–1153","access_date":"2026-12-03","relevant_information_supported":"Ōpape Reserve established 17 April 1866 for surrendered Whakatōhea on Ngāti Rua land.","source_classification":"tribunal_evidence","access_status":"accessible"},
    {"source_id":"SRC-V2-033","full_title":"Wai 1750, A011 – Settlement negotiations history","author_or_organisation":"Waitangi Tribunal","publication_date":null,"source_type":"Waitangi Tribunal document","direct_url":"https://forms.justice.govt.nz/search/Documents/WT/wt_DOC_175026028/Wai 1750, A011.pdf","page_section_reference":"Pages 22–26","access_date":"2026-12-03","relevant_information_supported":"1996 deed signed 1 October 1996, not ratified, terminated 1998; 2017 AIP.","source_classification":"tribunal_evidence","access_status":"accessible"},
    {"source_id":"SRC-V2-034","full_title":"Sim Commission – Royal Commission of Inquiry into Confiscated Native Lands","author_or_organisation":"Waitangi Tribunal","publication_date":null,"source_type":"Waitangi Tribunal report","direct_url":"https://www.waitangi-tribunal.govt.nz","page_section_reference":"Section 6.11.1","access_date":"2026-12-03","relevant_information_supported":"Sim Commission sat in Ōpōtiki 23–25 March 1927; recommended £300 per annum.","source_classification":"tribunal_report","access_status":"accessible"},
    {"source_id":"SRC-V2-035","full_title":"Whakatōhea Claims Settlement Bill – Departmental Disclosure Statement","author_or_organisation":"New Zealand Legislation","publication_date":"2024","source_type":"Legislative disclosure","direct_url":"https://disclosure.legislation.govt.nz","page_section_reference":null,"access_date":"2026-12-03","relevant_information_supported":"Settlement $100m; 33 sites; 5,000 ha marine space.","source_classification":"government_record","access_status":"accessible"},
    {"source_id":"SRC-V2-036","full_title":"Crown and iwi settle three decades of negotiations","author_or_organisation":"New Zealand Government (Beehive)","publication_date":"2024-05-28","source_type":"Government media release","direct_url":"https://www.beehive.govt.nz","page_section_reference":null,"access_date":"2026-12-03","relevant_information_supported":"2024 Act third reading; $100m; 5,000 ha aquaculture; 33 sites.","source_classification":"government_record","access_status":"accessible"},
    {"source_id":"SRC-V2-037","full_title":"Te Tāwharau o Te Whakatōhea Trust Deed","author_or_organisation":"Te Arawhiti","publication_date":null,"source_type":"Trust deed","direct_url":"https://www.tearawhiti.govt.nz","page_section_reference":"Clause 3.2","access_date":"2026-12-03","relevant_information_supported":"Trustee composition: up to two hapū trustees per hapū, up to three general, one rangatahi.","source_classification":"legal_document","access_status":"accessible"},
    {"source_id":"SRC-V2-038","full_title":"Wai 1750 – Whakatōhea Māori Trust Board establishment","author_or_organisation":"Waitangi Tribunal","publication_date":null,"source_type":"Waitangi Tribunal document","direct_url":"https://forms.justice.govt.nz/search/Documents/WT/wt_DOC_175026028/Wai 1750, A011.pdf","page_section_reference":"Sections 10.1, 10.3","access_date":"2026-12-03","relevant_information_supported":"Trust Board established 1952 under Maori Purposes Act 1949; 12 members, two per hapū.","source_classification":"tribunal_evidence","access_status":"accessible"},
    {"source_id":"SRC-V2-039","full_title":"Ōhiwa Harbour fishing places and Te Ūpokorehe associations","author_or_organisation":"Waitangi Tribunal","publication_date":null,"source_type":"Waitangi Tribunal document","direct_url":"https://forms.justice.govt.nz/search/Documents/WT/wt_DOC_177663726/Wai 1750, A019.pdf","page_section_reference":"Map 3.2 and Te Upokorehe section","access_date":"2026-12-03","relevant_information_supported":"Te Karaka, Kakaho streams; five marae associated with Te Ūpokorehe.","source_classification":"tribunal_evidence","access_status":"accessible"},
    {"source_id":"SRC-V2-040","full_title":"Mokomoko – Dictionary of New Zealand Biography","author_or_organisation":"Te Ara","publication_date":null,"source_type":"Biography","direct_url":"https://teara.govt.nz","page_section_reference":null,"access_date":"2026-12-03","relevant_information_supported":"Mokomoko denied responsibility for Völkner's killing.","source_classification":"secondary_academic","access_status":"accessible"},
    {"source_id":"SRC-V2-041","full_title":"The death penalty – Mokomoko","author_or_organisation":"NZHistory","publication_date":"2020-03-27","source_type":"Government history website","direct_url":"https://nzhistory.govt.nz","page_section_reference":null,"access_date":"2026-12-03","relevant_information_supported":"Mokomoko executed 17 May 1866; denied responsibility.","source_classification":"government_record","access_status":"accessible"},
    {"source_id":"SRC-V2-042","full_title":"Ngāti Muriwai – evidence and submissions","author_or_organisation":"Waitangi Tribunal / High Court","publication_date":null,"source_type":"Tribunal and court documents","direct_url":"https://forms.justice.govt.nz","page_section_reference":"Paragraphs [451]–[453]","access_date":"2026-12-03","relevant_information_supported":"Ngāti Muriwai as separate hapū since 1870s split; practical exclusion from Ōmarumutu.","source_classification":"tribunal_evidence","access_status":"accessible"},
    {"source_id":"SRC-V2-043","full_title":"Whakatōhea Deed of Settlement – Summary","author_or_organisation":"Te Tari Whakatau","publication_date":"2023-05-27","source_type":"Deed summary","direct_url":"https://whakatau.govt.nz","page_section_reference":null,"access_date":"2026-12-03","relevant_information_supported":"Deed signed 27 May 2023; $100m; 33 sites; final settlement of historical claims.","source_classification":"legal_document","access_status":"accessible"},
    {"source_id":"SRC-V3-044","full_title":"Māori Maps — Ōmarumutu Marae","author_or_organisation":"Māori Maps","publication_date":null,"source_type":"Direct marae profile","direct_url":"https://maorimaps.com/marae/%C5%8Dmarumutu","page_section_reference":null,"access_date":"2026-12-04","relevant_information_supported":"Marae, hapū, wharenui, wharekai, maunga, awa and waka associations.","source_classification":"marae_profile","access_status":"accessible"},
    {"source_id":"SRC-V3-045","full_title":"Māori Maps — Ōpape Marae","author_or_organisation":"Māori Maps","publication_date":null,"source_type":"Direct marae profile","direct_url":"https://maorimaps.com/marae/opape","page_section_reference":null,"access_date":"2026-12-04","relevant_information_supported":"Marae, hapū, wharenui, wharekai, maunga, awa and waka associations.","source_classification":"marae_profile","access_status":"accessible"},
    {"source_id":"SRC-V3-046","full_title":"Māori Maps — Waiaua Marae","author_or_organisation":"Māori Maps","publication_date":null,"source_type":"Direct marae profile","direct_url":"https://maorimaps.com/mi/marae/waiaua","page_section_reference":null,"access_date":"2026-12-04","relevant_information_supported":"Ngāti Patumoana (Ngāti Patu), Ruamoko (opened 1899), Te Puritanga, Mākeo and Waiaua.","source_classification":"marae_profile","access_status":"accessible"},
    {"source_id":"SRC-V3-047","full_title":"Māori Maps — Terere Marae","author_or_organisation":"Māori Maps","publication_date":null,"source_type":"Direct marae profile","direct_url":"https://maorimaps.com/mi/marae/terere","page_section_reference":null,"access_date":"2026-12-04","relevant_information_supported":"Ngāti Ngāhere, Te Iringa, Whiripare, Maungarangi, Ōtara and Pakihi.","source_classification":"marae_profile","access_status":"accessible"},
    {"source_id":"SRC-V3-048","full_title":"Māori Maps — Ōpeke Marae","author_or_organisation":"Māori Maps","publication_date":null,"source_type":"Direct marae profile","direct_url":"https://www.maorimaps.com/marae/%C5%8Dpeke","page_section_reference":null,"access_date":"2026-12-04","relevant_information_supported":"Ngāti Īrapuaia/Ngāti Ira, Irapuaia, Te Kurapare, Mātiti, Ruahema, Te Awa a Tamatea/Waioweka and alternate marae names.","source_classification":"marae_profile","access_status":"accessible"},
    {"source_id":"SRC-V3-049","full_title":"Māori Maps — Roimata Marae","author_or_organisation":"Māori Maps","publication_date":null,"source_type":"Direct marae profile","direct_url":"https://maorimaps.com/marae/roimata","page_section_reference":null,"access_date":"2026-12-04","relevant_information_supported":"Te Ao Marama, profile spelling of wharekai, Hiwarau, Te Karaka and Tairongo.","source_classification":"marae_profile","access_status":"accessible"},
    {"source_id":"SRC-V3-050","full_title":"Māori Maps — Kutarere Marae","author_or_organisation":"Māori Maps","publication_date":null,"source_type":"Direct marae profile","direct_url":"https://maorimaps.com/marae/kutarere","page_section_reference":null,"access_date":"2026-12-04","relevant_information_supported":"Te Poho o Tamaterangi, Ani-i-waho, Tirotirowhitu and Kutarere awa.","source_classification":"marae_profile","access_status":"accessible"},
    {"source_id":"SRC-V3-051","full_title":"Māori Maps — Maromahue Marae","author_or_organisation":"Māori Maps","publication_date":null,"source_type":"Direct marae profile","direct_url":"https://maorimaps.com/marae/maromahue","page_section_reference":null,"access_date":"2026-12-04","relevant_information_supported":"Pouwharekura, Pukenui-o-raho, Waiotahe/Waiotahi and profile-internal spelling variation for Te Poho o Kahungunu(i).","source_classification":"marae_profile","access_status":"accessible"},
    {"source_id":"SRC-V3-052","full_title":"Whakatōhea Deed of Settlement Schedule: Documents","author_or_organisation":"Te Tari Whakatau","publication_date":"2023-05-27","source_type":"Settlement schedule","direct_url":"https://whakatau.govt.nz/assets/Treaty-Settlements/FIND_Treaty_Settlements/Whakatohea/DOS_documents/Whakatohea-Documents-Schedule-27-May-2023.pdf#page=9","page_section_reference":"PDF p. 8, Waiaua statement of association","access_date":"2026-12-04","relevant_information_supported":"Te Pahi fortified pā of Ngāti Ngāhere at Waiaua River–Te Māpara stream confluence; Waiaua and Ōmarumutu pepeha include wharekai names.","source_classification":"legal_document","access_status":"accessible"},
    {"source_id":"SRC-V3-053","full_title":"Local knowledge supplied in this review","author_or_organisation":"Local knowledge supplied in this review","publication_date":null,"source_type":"Community review","direct_url":null,"page_section_reference":null,"access_date":"2026-12-04","relevant_information_supported":"Preferred Roimata wharekai spelling: Umu Tao Noa a Tairongo; confirmation that Te Rere and Terere refer to the same marae.","source_classification":"community_review","access_status":"accessible"}
  ]
}
```

### `coverage_v3.json`

```json
{
  "version": "3.1",
  "generated": "2026-12-04",
  "coverage": {
    "collection_area": "Whakatōhea and the Ōpōtiki region, Eastern Bay of Plenty, New Zealand.",
    "categories_covered": [
      "Iwi and hapū identities, including contested statuses",
      "Marae, wharenui and settlements",
      "Maunga, awa, harbour and coastal features",
      "Tūpuna and documented whakapapa relationships",
      "Historical events (pre-contact, Musket Wars, Völkner, Te Tarata, raupatu, Ōpape Reserve, Sim Commission, settlement)",
      "Governance and organisational records"
    ],
    "record_counts": {
      "entities": 69,
      "relationships": 60,
      "assertions": 27,
      "name_variants": 20,
      "events": 15,
      "sources": 53
    },
    "iwi_and_hapū_coverage": {
      "iwi": [
        "Whakatōhea"
      ],
      "hapū_recognised_in_settlement": [
        "Ngāti Rua (Ngāti Ruatākena)",
        "Ngāi Tamahaua (Ngāi Tama)",
        "Ngāti Patumoana (Ngāti Patu)",
        "Ngāti Ngāhere",
        "Ngāti Ira",
        "Te Ūpokorehe (status contested)"
      ],
      "additional_group_recorded": [
        "Ngāti Muriwai (contested seventh hapū)"
      ]
    },
    "wharenui_coverage": [
      "Tūtāmure (Ōmarumutu)",
      "Muriwai (Ōpape)",
      "Ruamoko (Waiaua)",
      "Te Iringa (Te Rere)",
      "Irapuaia (Ōpeke)",
      "Te Ao Marama (Roimata)",
      "Te Poho o Tamaterangi (Kutarere)",
      "Te Poho o Kahungunu (Maromahue)"
    ],
    "tūpuna_coverage": [
      "Tarawa",
      "Tautūrangi",
      "Muriwai",
      "Tūtāmure"
    ],
    "known_gaps": [
      "Full whakapapa tables linking all tūpuna to specific hapū are not exhaustively collected.",
      "Some Māori Land Court minute books and Native Land Court records were not directly ingested.",
      "Detailed hapū-specific associations for Maungarangi and other maunga remain leads; direct profile associations for Mātiti and Ruahema at Ōpeke are recorded.",
      "Oral histories held in private collections are not included.",
      "Exact boundaries of many historical pā and papakāinga are not geo-referenced.",
      "Turangapikitoi and Rongopopoia marae histories not collected."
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
        "sources": [
          "SRC-V2-027",
          "SRC-V2-028",
          "SRC-V2-029"
        ]
      },
      {
        "issue": "Ngāti Muriwai status",
        "description": "Described as a seventh hapū in some contexts; separate status contested.",
        "sources": [
          "SRC-V2-029",
          "SRC-V2-042"
        ]
      },
      {
        "issue": "Mākeo as maunga for all hapū",
        "description": "A Waitangi Tribunal document records an iwi-wide statement, but specific marae and hapū associations are recorded separately. Blanket scope not treated as uncontested customary relationship for every hapū.",
        "sources": [
          "SRC-024",
          "SRC-V2-026"
        ]
      },
      {
        "issue": "Rohe boundaries",
        "description": "Different descriptions exist (Te Ara summary; 1920 evidence; TKM map). Preserved separately.",
        "sources": [
          "SRC-005",
          "SRC-008"
        ]
      },
      {
        "issue": "Roimata wharekai spelling",
        "description": "Māori Maps displays Te Umutao Noa a Tairongo; a local reviewer requests Umu Tao Noa a Tairongo as the preferred display spelling. Both forms are preserved with provenance.",
        "sources": [
          "SRC-V3-049",
          "SRC-V3-053"
        ]
      },
      {
        "issue": "Maromahue profile spellings",
        "description": "Māori Maps uses Kahungunui/Kahungunu for Te Poho o Kahungunu(i), and Waiotahe/Waiotahi for the associated awa in different parts of the profile. These differences are retained pending local confirmation.",
        "sources": [
          "SRC-V3-051"
        ]
      }
    ],
    "areas_requiring_later_investigation": [
      "Verification of full whakapapa and hapū-specific descent lines.",
      "Geo-referencing of pā, wāhi tapu and papakāinga.",
      "Comparative analysis of Crown and Māori accounts of 1865 events.",
      "Clarification of Te Ūpokorehe and Ngāti Muriwai status through community verification.",
      "Detailed histories of Turangapikitoi and Rongopopoia marae."
    ],
    "wharekai_coverage": [
      "Hine-i-Kauia (Ōmarumutu)",
      "Tapairu (Ōpape)",
      "Te Puritanga (Waiaua)",
      "Whiripare (Terere/Te Rere)",
      "Te Kurapare (Ōpeke)",
      "Umu Tao Noa a Tairongo (Roimata; local preferred spelling)",
      "Ani-i-waho (Kutarere)",
      "Pouwharekura (Maromahue)"
    ]
  }
}
```

---

## C. `validation_report_v3.json`

```json
{
  "version": "3.1",
  "generated": "2026-12-04",
  "validation": {
    "json_parse": {
      "status": "pass",
      "files_checked": [
        "entities_v3.json",
        "relationships_v3.json",
        "assertions_v3.json",
        "name_variants_v3.json",
        "events_v3.json",
        "sources_v3.json",
        "coverage_v3.json",
        "reconciliation_report.json"
      ],
      "notes": "All files parse as valid JSON."
    },
    "id_uniqueness": {
      "status": "pass",
      "checks": [
        "entity_ids unique",
        "relationship_ids unique",
        "assertion_ids unique",
        "variant_ids unique",
        "event_ids unique",
        "source_ids unique"
      ],
      "notes": "No duplicate IDs found within any ID category."
    },
    "entity_reference_integrity": {
      "status": "pass",
      "checks": [
        "All relationship subject_entity_id values resolve to existing entities.",
        "All relationship object_entity_id values resolve to existing entities.",
        "All assertion subject_entity_id values resolve to existing entities.",
        "All event associated_entity_ids values resolve to existing entities.",
        "All name_variant associated_entity_id values resolve to existing entities."
      ],
      "notes": "All relationship, assertion, event and name-variant entity references resolve after the V3.1 additions."
    },
    "source_reference_integrity": {
      "status": "pass",
      "checks": [
        "All entity source_references resolve to existing source IDs.",
        "All relationship source_references resolve to existing source IDs.",
        "All assertion source_id values resolve to existing source IDs.",
        "All event source_references resolve to existing source IDs.",
        "All name_variant source_id values resolve to existing source IDs."
      ],
      "notes": "All record source references resolve after adding SRC-V3-044 through SRC-V3-053."
    },
    "v1_accounting": {
      "status": "pass",
      "checks": [
        "All 43 V1 entities accounted for in reconciliation_report.json.",
        "All 28 V1 relationships accounted for.",
        "All 15 V1 assertions accounted for.",
        "All 8 V1 name variants accounted for (NV-008 rekeyed to NV-V2-001; NV-005 macron form added as NV-V3-001).",
        "All 12 V1 events accounted for (EVT-005 rekeyed to EVT-V2-001; EVT-007 incorporated into EVT-006).",
        "All 25 V1 sources accounted for."
      ],
      "notes": "No V1 record has been silently discarded. Every V1 record appears in the reconciliation report with a status."
    },
    "contested_status_preservation": {
      "status": "pass",
      "checks": [
        "Te Ūpokorehe status remains encoded as 'hapū_or_iwi' with dispute_status 'unresolved'.",
        "Ngāti Muriwai status remains 'disputed'.",
        "Mākeo blanket iwi-wide statement is retained as source-specific (AST-V2-005) and not converted into a blanket customary relationship.",
        "Rohe boundary descriptions are preserved as separate source-specific assertions (AST-V2-001, AST-V2-002)."
      ]
    },
    "v3_additions": {
      "status": "pass",
      "added_entities": 27,
      "added_relationships": 30,
      "added_assertions": 12,
      "added_events": 4,
      "added_sources": 22,
      "added_name_variants": 9,
      "notes": "Recomputed from the V3 dataset's original additions plus this source-backed marae detail consolidation."
    },
    "remaining_unresolved_items": [
      {
        "item": "REL-022 (V1 blanket Mākeo relationship)",
        "status": "intentionally not restored",
        "reason": "Superseded by source-specific V2 approach (REL-V2-009, AST-V2-005 to AST-V2-007). Documented in reconciliation report."
      },
      {
        "item": "Full whakapapa verification",
        "status": "outstanding",
        "reason": "Requires Māori Land Court minute books and community verification; outside scope of data reconciliation task."
      },
      {
        "item": "Te Ūpokorehe and Ngāti Muriwai status",
        "status": "requires_community_verification",
        "reason": "Preserved as contested; cannot be resolved by dataset reconciliation."
      },
      {
        "item": "Maunga associations sourced only to Wikipedia (Tarakeha→Ngāi Tamahaua via REL-V2-010; Maungarangi→Ngāti Ngāhere via REL-V2-011)",
        "status": "source_identified_only",
        "reason": "V1 used Wikipedia; V3 retains as discovery lead and flags for further verification."
      },
      {
        "item": "Maromahue profile-internal spellings (Te Poho o Kahungunu(i), Waiotahe/Waiotahi)",
        "status": "source_conflict_preserved",
        "reason": "Both forms occur in different parts of the Māori Maps profile; retained pending local confirmation."
      }
    ]
  }
}
```

---

## Final Delivery Summary

| Item | Detail |
|---|---|
| **V1 records retained** | 43 entities, 28 relationships, 15 assertions, 8 name variants, 12 events, 25 sources — all accounted for |
| **V1 records restored in V3** | 8 wharenui entities, 4 tūpuna entities, 8 relationships, 10 assertions, 4 events, 12 sources |
| **V2 additions retained** | 12 entities (Hiwarau, Tirotirowhitu, Pukenui-o-raho, Te Karaka, Kakaho, Tairongo, Te Tarata, Ngāti Muriwai, Maungarangi, organisations), 15+ relationships, 14+ assertions, 5 events, 10+ sources |
| **Unresolved source references fixed** | 11/11 (10 by restoring V1 sources; 1 class by correcting SRC-V2-024 → SRC-024) |
| **Contested statuses preserved** | Te Ūpokorehe remains `hapū_or_iwi` with `unresolved` dispute status; Ngāti Muriwai remains `disputed`; Mākeo blanket statement retained only as source-specific |
| **Intentional non-restorations** | REL-022 (blanket Mākeo relationship) — superseded by source-specific V2 records; documented |
| **JSON validity** | All files parse |
| **ID uniqueness** | Pass |
| **Entity/relationship/assertion/event references** | All resolve |
| **Remaining items for human/community review** | Full whakapapa verification; Te Ūpokorehe and Ngāti Muriwai status; Wikipedia-only maunga associations (REL-V2-010, REL-V2-011); Turangapikitoi and Rongopopoia marae histories |

The nine files above (reconciliation report, seven V3 dataset files, validation report) constitute the complete V3 delivery. V1 and V2 remain unchanged.