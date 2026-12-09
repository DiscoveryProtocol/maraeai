# Marae-AI
> [!NOTE]
> A Discovery Protocol Project - Discover, Learn, Apply in the Land of Discovery.
> Small Language Model (SLM) Ai Development 

## Developing a specialised language model and Indigenous knowledge engine

MaraeAI is a from-scratch small language model (SLM) development project. It tests an alternative approach to AI architecture, knowledge representation and information processing.

The project began by examining problems in existing AI development approaches, including unnecessary computational complexity, dependence on resource-intensive infrastructure and the use of methods that may be more complicated than the problem requires.

The central research question is:

**Can a useful specialised language model be built around structured knowledge, explicit relationships and efficient processing, rather than relying on computationally intensive techniques by default?**

MaraeAI is the core SLM project. The Māori knowledge dataset is its initial real-world test dataset, chosen so the architecture can be developed and evaluated against meaningful cultural information rather than abstract or artificial examples.

The longer-term direction is an **Indigenous Knowledge Engine**: an architecture that can support different Indigenous cultures, with each culture able to develop, maintain and govern its own knowledge dataset.

## Why Māori knowledge is the first dataset

MaraeAI takes its name from its initial Māori knowledge focus. Building the first dataset around the developer's own culture provides a practical environment for testing how the system handles entities, language, context, relationships, source material and culturally specific knowledge.

The Māori dataset is the starting test case, not the limit of the architecture. The intention is to develop a reusable core that can support other Indigenous knowledge datasets without treating different cultures as interchangeable or forcing them into one shared cultural model.

Each dataset must be able to preserve its own language, terminology, structures, context, sources and governance requirements.

## Core architecture and application layer

The project has two connected development tracks:

### 1. MaraeAI core — the SLM and knowledge engine

The core is the experimental language-model and knowledge architecture being developed from scratch. It investigates how structured data, entity relationships, contextual matching, deterministic processing and model-based language capabilities can work together.

Key areas of research include:

- Structured knowledge representation.
- Entity recognition and entity linking.
- Explicit and candidate relationship extraction.
- Contextual and weighted retrieval.
- Concept mapping and terminology relationships.
- Evidence, source provenance and confidence handling.
- Efficient processing and reduced infrastructure requirements.
- Human feedback, auditing and refinement.

The project does not assume that vector search, embeddings or other machine-learning techniques are always unnecessary. It investigates when structured and deterministic methods are sufficient, where model-assisted methods add value, and whether a hybrid architecture can provide a better balance.

### 2. Application layer — using and testing the system

Because the initial dataset is Māori knowledge, an application layer is being developed over the core. This provides a practical interface for interacting with the dataset and testing the developing engine.

The application is not the SLM itself. It is a way to use, inspect and evaluate the underlying knowledge and model capabilities during development.

It allows the project to test real queries, retrieval behaviour, entity matching, relationship discovery, responses and data quality. The application layer can evolve independently from the core engine and should not determine or alter the underlying meaning of knowledge records.

## Initial technical foundation

The early prototype uses Python and SQLite to test structured retrieval and matching.

| Component | Current foundation |
|---|---|
| Programming language | Python |
| Knowledge storage | SQLite |
| Retrieval experiments | Keyword matching and weighted scoring |
| Processing experiments | Deterministic application logic |
| Result handling | Confidence thresholds and tie handling |
| Refinement experiments | Human feedback and weight adjustment |

This foundation is an early experimental engine, not a claim that a complete SLM has already been trained or implemented. The project is testing and extending the architecture incrementally.

## Knowledge architecture

The developing knowledge system separates five kinds of records:

- **Entities:** identifiable people, groups, places, organisations, concepts and other subjects.
- **Relationships:** connections between entities, with a defined relationship type and supporting evidence.
- **Assertions:** statements or claims made by a source or contributor.
- **Events:** happenings and their participants, places and time context.
- **Sources:** publications, websites, records and other material from which information is obtained.

Entities are independent records. A tūpuna, maunga, awa, moana, waka, iwi, hapū, marae, wharenui, settlement or organisation can each exist in its own right and connect to many other entities. Connections are stored separately rather than duplicating an entity under another record.

Relationship types must remain distinct. Whakapapa, affiliation, customary association, historical connection, geographic association and contemporary association are not interchangeable. A geographic connection, shared term or appearance in the same article does not by itself establish whakapapa or authority.

### Relationship and concept discovery

A central research goal is to move beyond matching isolated keywords.

The system should be able to recognise references to entities in source material, link those references to the correct records and analyse context for possible relationships—even when a source does not explicitly state every connection.

Possible connections must remain distinguishable from documented and reviewed relationships. A model suggestion is a candidate, not proof.

Concept mapping is related but separate. For example, *karakia* may connect contextually to ideas such as prayer, blessing, spirituality or religion. These concepts are not thereby made equivalent. Conceptual pathways must not be confused with evidence of a relationship between particular people, places or communities.

## Public sources, data auditing and verification

The initial Māori dataset is being researched using publicly accessible material. Sources may include iwi, hapū and marae websites, government and public registries, published research, historical records and other openly accessible sources.

**Using a public source does not mean MaraeAI has permission, endorsement or authority from the iwi, hapū, marae or people discussed in that source.** The project does not currently claim hapū permission, endorsement, partnership or authority to represent the communities whose publicly available information may be included in the research.

Public availability also does not automatically make information accurate, complete, current, culturally authoritative or suitable for every use. Information is not treated as verified simply because it appears online or in a publication.

The data-auditing and verification process is intended to:

1. **Record provenance:** retain the source name, URL or location, publication details where available, and date accessed.
2. **Preserve context:** record what the source actually says and avoid presenting an extracted summary as the original account.
3. **Separate claims from findings:** distinguish a source's statement from something independently corroborated or verified.
4. **Cross-check information:** compare relevant sources where possible, while recognising that multiple sources may repeat the same original account.
5. **Audit relationships independently:** do not infer whakapapa, affiliation, customary authority or endorsement from proximity, shared terminology or a general association.
6. **Track review status:** distinguish sourced, cross-checked, unverified, disputed, inferred and further-review-needed information.
7. **Retain uncertainty and corrections:** do not silently resolve conflicting accounts; record limitations and update records when better evidence becomes available.

Where appropriate, cultural knowledge and relationships require review or confirmation by people and communities with relevant knowledge and authority. Technical auditing cannot substitute for that authority or for direct engagement.

The use of public material is a research and prototyping approach, not a claim that everything publicly accessible is unrestricted for every purpose. Copyright, source conditions, privacy, cultural sensitivity and applicable restrictions must still be considered. Private, restricted or confidential knowledge is not to be treated as available for collection merely because the system could technically store it.

## Development principles

1. **Architecture before technology:** choose methods based on the problem, not popularity.
2. **Keep entities independent:** record an entity once and connect it through relationships.
3. **Keep relationships distinct:** do not collapse different kinds of connection into one generic link.
4. **Separate evidence from inference:** make the source and status of a connection visible.
5. **Preserve cultural context:** do not assume one culture's categories or structures apply to another.
6. **Build incrementally:** test capabilities against real examples before treating them as reliable.
7. **Use complexity where it adds value:** investigate structured, deterministic, probabilistic and hybrid methods on their merits.

## Development status and research areas

MaraeAI is an active research and development project. The early Python/SQLite prototype provides a foundation for testing structured data and weighted retrieval. The SLM core and the application layer are being developed and evaluated as connected but distinct parts of the project.

Current and planned research areas include:

- Improving entity recognition and matching.
- Refining weighted retrieval and confidence handling.
- Developing independent entity records and many-to-many relationships.
- Building source, assertion and evidence tracking.
- Testing entity linking and contextual relationship extraction.
- Developing reusable concept maps and contextual pathways.
- Evaluating deterministic, model-assisted and hybrid approaches.
- Testing the system through the Māori dataset and application layer.
- Auditing for incorrect matches, unsupported inferences and missing context.
- Exploring how the core architecture can support independently governed Indigenous datasets.

New capabilities should be evaluated against real examples for accuracy, explainability, computational cost and practical usefulness. The project does not assume that one method will solve every task.

## Long-term objective

The long-term objective is to develop a specialised SLM and an extensible Indigenous knowledge engine: a system that can help organise, retrieve, connect and explore knowledge while preserving the context and distinctions of each culture's dataset.

MaraeAI begins with Māori knowledge as its first test environment. The wider ambition is to make the underlying architecture adaptable so other Indigenous communities can build and govern their own datasets on their own terms.

The system is intended to support knowledge exploration, not to decide cultural authority, settle contested histories or replace community knowledge and decision-making.

**Build the core. Test it with real knowledge. Discover the connections.**
