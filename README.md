# MaraeAI
### A Māori Knowledge Discovery System

MaraeAI is an experimental project exploring how Māori-related knowledge can be organised, searched and connected through structured data and lightweight software.

The project investigates whether useful knowledge discovery can be achieved through well-designed data structures, explicit relationships, contextual matching and transparent retrieval—without making vector databases or computationally intensive methods the default for every task.

MaraeAI is a prototype and research project. It is not presented as a complete or authoritative source of Māori knowledge, and it does not replace the knowledge, judgement or authority of iwi, hapū, marae or their knowledge holders.

## What MaraeAI is exploring

The system is being developed around several connected capabilities:

- **Structured knowledge:** store identifiable people, groups, places, organisations, events and concepts as independent records.
- **Relationship mapping:** represent how entities are connected, including whakapapa, affiliation, customary association, historical connection, geographic association and contemporary association.
- **Entity linking:** recognise names and references in source material and link them to the correct entity records.
- **Relationship discovery:** identify possible connections that may be implied by context, not only relationships stated in an explicit sentence.
- **Concept mapping:** explore related terms and ideas through contextual pathways, while preserving distinctions between concepts.
- **Evidence and provenance:** retain where information came from and distinguish sourced statements from interpretations, inferred connections and unverified material.

A key design principle is that an entity is recorded once and connected to other entities through separate relationship records. For example, a maunga, awa, tūpuna, waka, iwi, hapū or marae can each exist independently and have many different connections. A connection does not automatically establish another kind of relationship.

## Current technical approach

The initial prototype uses Python and SQLite, with conventional software logic for data retrieval and matching.

| Component | Current approach |
|---|---|
| Programming language | Python |
| Knowledge storage | SQLite |
| Retrieval | Keyword matching and weighted scoring |
| Processing | Deterministic application logic |
| Result handling | Confidence thresholds and tie handling |
| Refinement | Human feedback and weight adjustment |

The current engine provides a foundation for testing keyword matching, weighted retrieval and confidence controls. It should not be confused with a completed language model or a fully implemented relationship-discovery system.

The wider architecture is being developed incrementally. Structured entity and relationship records, source tracking, contextual summaries, entity linking and concept mapping are part of the evolving design.

### Design principles

1. **Keep entities independent.** Do not duplicate a person, place or group just because it is connected to another record.
2. **Keep relationships distinct.** Whakapapa, affiliation, customary association, historical connection and geographic association are not interchangeable.
3. **Separate evidence from inference.** A possible connection identified by the system is a candidate for review, not an established fact.
4. **Preserve context.** A keyword match or shared location alone does not prove a relationship.
5. **Keep provenance.** Information should remain traceable to the source from which it was obtained.
6. **Use the simplest suitable method.** Structured retrieval and deterministic processing should be tested before adding more complex techniques where they are not yet needed.

## Public sources, data auditing and verification

The current research and prototype use information from publicly accessible sources. These may include publicly available iwi, hapū and marae websites, government and public registries, published research, historical records and other openly accessible material.

**Using a public source is not the same as having permission or endorsement from the iwi, hapū, marae or people discussed in that source.** MaraeAI does not currently claim hapū permission, endorsement, partnership or authority to represent the communities whose publicly available information may be included in the research.

Public availability also does not automatically make information accurate, complete, current, culturally authoritative or suitable for every use. Information is therefore not treated as verified simply because it appears online or in a published source.

The project’s data-auditing and verification approach is to:

1. **Record the source.** Keep the source name, location or URL, publication details where available, and the date accessed.
2. **Preserve attribution and context.** Record what the source actually says and avoid presenting an extracted summary as the original account.
3. **Separate claims from findings.** Distinguish a statement made by a source from a fact independently verified by the project.
4. **Cross-check where possible.** Compare information with other relevant sources, while recognising that multiple sources may repeat the same original account.
5. **Audit relationships separately.** Do not infer whakapapa, affiliation, customary authority or endorsement from proximity, shared terminology or a general association.
6. **Assign a review status.** Keep information distinguishable as sourced, cross-checked, unverified, disputed, inferred or requiring further review.
7. **Retain uncertainty and corrections.** Do not silently resolve conflicting accounts. Record limitations and update records when better evidence becomes available.

Where appropriate, cultural knowledge and relationships require review or confirmation by people and communities with relevant knowledge and authority. The project recognises that a technical audit cannot substitute for that authority or for direct engagement.

The initial use of public material is a research and prototyping approach, not a claim that all publicly accessible information is unrestricted for every purpose. Copyright, source conditions, privacy, cultural sensitivity and any applicable restrictions must still be considered. Private, restricted or confidential knowledge is not to be treated as available for collection merely because the system could technically store it.

## Knowledge structure

The developing knowledge architecture separates five kinds of records:

- **Entities:** the people, groups, places, organisations, concepts and other identifiable subjects being described.
- **Relationships:** the connections between entities, including their type and supporting evidence.
- **Assertions:** statements or claims made by a source or contributor.
- **Events:** identifiable happenings and their participants, places and time context.
- **Sources:** the records, publications, websites and other materials from which information is obtained.

This separation is intended to make information easier to inspect, correct, trace and extend. The application layer can decide how records are displayed without changing the underlying meaning or status of the knowledge.

## Relationship and concept discovery

Relationship mapping is a central research focus for MaraeAI.

The aim is to move beyond simply finding matching words. The system should be able to recognise references to entities, resolve them to the appropriate records, and examine the context for possible relationships.

For example, an article may mention a tūpuna, a maunga and a hapū without explicitly describing every connection between them. MaraeAI is being designed to investigate whether those connections can be identified as candidates, supported by the relevant passages and source records, and then reviewed.

Concept mapping is a related but separate task. A concept such as *karakia* may be connected to ideas such as prayer, blessing, spirituality or religion through contextual pathways. These connections do not mean the concepts are identical. Conceptual relationships must also remain separate from claims about particular people, places or communities.

The system will investigate a hybrid approach: deterministic structures and recorded relationships as the foundation, with model-assisted suggestions where useful. Similarity or model-generated suggestions are not proof.

## Development status and next steps

MaraeAI is under active development. The prototype is being used to test the foundations before expanding the architecture.

Current areas of investigation include:

- Improving entity and keyword matching.
- Refining weighted scoring and confidence handling.
- Developing independent entity records and many-to-many relationships.
- Adding source and evidence tracking.
- Testing entity recognition and entity linking.
- Exploring contextual relationship extraction.
- Developing reusable concept maps and contextual pathways.
- Auditing results for incorrect matches, unsupported inferences and missing context.

New capabilities should be tested against actual examples and reviewed for accuracy, explainability and practical value before being treated as reliable features.

## Project objective

The objective is to develop a lightweight, transparent and carefully governed knowledge-discovery system that can help people explore information and connections across a specialised knowledge domain.

MaraeAI is not intended to decide who holds cultural authority, determine the truth of contested histories, or replace community knowledge and decision-making. Its role is to organise information, make sources traceable, identify possible connections and make uncertainty visible.

**Explore knowledge. Discover connections. Keep the evidence visible.**
