# Small Language Model Development
### Exploring alternative approaches to AI architecture, knowledge representation and intelligent systems

## Project Overview

This project explores alternative approaches to developing specialised AI systems through structured knowledge, modern database architecture, lightweight processing and conventional software engineering.

The motivation came from auditing existing AI development approaches and questioning whether computationally intensive techniques are always necessary to solve problems involving structured knowledge, information retrieval and domain-specific relationships.

Rather than automatically defaulting to vector-based knowledge representations, embedding pipelines and computationally intensive mathematical processing, this project investigates what can be achieved through taxonomy, schemas, relational data, weighted matching and explicit decision logic.

The objective is not to replace mainstream AI.

Large-scale AI systems have considerable value through their broad datasets, general knowledge, language capabilities and ability to handle unfamiliar or complex tasks. Those capabilities remain important and are intended to complement smaller, specialised systems.

The wider exploration is whether specialised knowledge capabilities can be developed and operated more efficiently alongside mainstream AI, using an architecture appropriate to the problem being solved.

---

## 1. The Original Problem: Questioning Established AI Development Approaches

A central motivation was recognising that some modern AI development approaches introduce considerable computational, mathematical and infrastructure complexity.

Vector-based approaches represent information in numerical spaces and use similarity calculations to identify relationships or retrieve relevant information.

These techniques have legitimate applications, particularly where information is unstructured, ambiguous or difficult to represent through explicit relationships.

However, they can also introduce additional requirements:

- Embedding generation and vector processing.
- Vector storage and indexing infrastructure.
- Similarity calculations and associated computational workloads.
- Specialised machine-learning and mathematical expertise.
- Additional development, maintenance and infrastructure dependencies.
- Increased hardware requirements for certain workloads and deployment scales.

The original observation was that this approach can resemble older computational design problems encountered in 1990s computing and gaming: as the number of objects, relationships and calculations increases, the processing workload can grow considerably.

The question became:

**Why construct computationally intensive representations of knowledge when some of those relationships can already be explicitly defined through structured data?**

Modern database systems already demonstrate how large quantities of information can be organised, indexed, queried and served efficiently without requiring every operation to involve GPU-heavy processing.

This project investigates whether those established software engineering principles can be applied more extensively to specialised AI development.

## 2. The Alternative: Taxonomy, Schemas and Structured Knowledge

The proposed approach is to represent suitable domain knowledge directly through structured data.

Instead of relying exclusively on mathematical similarity to discover relationships, information can be organised using:

- Entities and attributes.
- Taxonomies and hierarchies.
- Explicit relationships.
- Categories and classifications.
- Keywords and terminology.
- Relational database structures.
- Indexed queries and deterministic processing.

For example, a cultural knowledge dataset may contain relationships involving:

**Waka → Iwi → Hapū → Marae**

These relationships can be explicitly represented in a database and retrieved through conventional software operations.

The system does not need to reconstruct every relationship through vector similarity when the relationship is already known and appropriately represented in the data.

### Potential advantages

- Reduced computational overhead for suitable tasks.
- Less dependence on GPU-intensive infrastructure.
- Ability to operate on ordinary local hardware.
- Lower infrastructure and operating costs.
- Greater transparency and inspectability.
- Easier data maintenance and correction.
- Reduced dependence on specialised machine-learning development.
- Greater opportunities for domain specialists and smaller development teams to contribute.

This is not an argument that vector processing or machine learning should be abandoned. It is an investigation into selecting the appropriate computational method for each problem.

---

## 3. Hybrid AI: Mainstream AI and Specialised Systems

The intended direction is complementary rather than competitive.

### Mainstream AI

Large-scale AI remains useful for:

- General knowledge and broad information retrieval.
- Natural language understanding.
- Unfamiliar or unstructured questions.
- General reasoning and complex language tasks.
- Situations requiring knowledge beyond a specialised dataset.

### Small specialised systems

Smaller systems can provide focused capabilities for:

- Domain-specific knowledge.
- Structured information retrieval.
- Explicit relationships and taxonomies.
- Controlled terminology and classifications.
- Repeated, well-defined processing tasks.
- Local or resource-efficient deployment.

### Combined approach

The wider architectural concept is to use the appropriate system for the task.

Mainstream AI retains its broad capabilities, while specialised knowledge systems provide focused, structured and potentially more efficient processing where appropriate.

This project explores how these approaches could work together.

---

## 4. Initial Experimental Test Case: Marae Knowledge Engine

Marae was selected as the initial test dataset for exploring the proposed architecture.

It provides a useful domain for examining structured knowledge because it contains identifiable entities, terminology, categories and relationships.

The initial dataset includes entity types such as:

- Marae
- Iwi
- Hapū
- Waka
- Maunga
- Awa

The project uses these entities to investigate structured knowledge representation, hierarchical relationships, keyword matching, weighted retrieval and confidence controls.

**Marae is the initial experimental application, not the exclusive intended application of the wider architecture.**

The underlying approach may be applicable to other specialised knowledge domains.

Cultural information requires particular care. Relationships, terminology and knowledge provenance must be appropriately verified. A structured database does not automatically make its contents culturally authoritative or complete.

---

## 5. Current Marae Knowledge Engine Architecture

The initial implementation uses Python and SQLite.

It follows five main processing layers.

### Layer 1: Data and Schema

SQLite provides structured storage for:

- Entities.
- Taxonomies.
- Keywords.
- Relationships.
- Matching weights.
- Feedback records.

The database acts as the structured source of knowledge.

### Layer 2: Input Cleaner and Tokenizer

The input processing stage:

- Normalises user input.
- Removes common stop words.
- Extracts relevant terms.
- Identifies multi-word combinations.
- Prepares terms for database matching.

### Layer 3: Weight Accumulator Engine

The matching engine:

- Looks up relevant keywords.
- Retrieves associated entities.
- Accumulates matching weights.
- Ranks candidate results.

The current implementation uses conventional Python logic and SQLite queries rather than a neural embedding pipeline.

### Layer 4: Confidence Gates and Formatter

Explicit decision controls determine whether a result should be returned.

The implementation includes:

- Matching thresholds.
- Low-confidence handling.
- Tie detection.
- Structured response formatting.
- No-match handling.

The intention is to avoid presenting a weak or ambiguous match as an established answer.

### Layer 5: Human Feedback Loop

Human feedback can adjust matching weights.

Corrections and approvals provide a mechanism for refining retrieval without requiring conventional model retraining.

This is data-driven refinement rather than proof that the current engine is a trained language model.

### Processing flow

```text
User Input
    |
    v
Input Cleaner & Tokenizer
    |
    v
Keyword Matching
    |
    v
Weight Accumulator
    |
    v
Confidence Gates
    |
    v
Structured Response
    |
    v
Human Feedback
    |
    v
Database Refinement
```

---

## 6. Current Technology and Implementation

The initial prototype uses:

| Component | Technology |
|---|---|
| Programming language | Python |
| Knowledge storage | SQLite |
| Data processing | Conventional software logic |
| Retrieval | Keyword matching and weighted scoring |
| Decision controls | Explicit confidence and tie thresholds |
| Feedback | Database weight adjustment |

The original implementation was designed to avoid unnecessary external dependencies.

The current repository contains:

- `marae_engine.py`
- `marae_knowledge.db`
- `README.md`
- `.gitignore`
- `.gitattributes`

The implementation is lightweight and does not require a GPU for its current retrieval operations.

Performance claims, including sub-millisecond response times, require repeatable benchmarking before being treated as independently verified results.

---

## 7. Development Philosophy: Architecture Before Technology

The project follows a problem-first development approach.

Rather than selecting a technology because it is popular or widely used, the process begins by examining the actual problem.

The development approach is:

1. Identify the problem.
2. Audit existing approaches.
3. Examine their limitations and overhead.
4. Investigate alternative solutions.
5. Design an architecture around the requirements.
6. Build a working implementation.
7. Test and audit its behaviour.
8. Identify weaknesses and refine the design.

AI-assisted development can help with implementation, research and technical exploration.

However, generated code and recommendations must be examined rather than accepted automatically.

Architecture, validation, quality assurance and human decision-making remain important throughout development.

The project is an exploration of how people with systems architecture, auditing and domain knowledge skills can contribute to modern AI development without necessarily being advanced mathematical specialists or professional programmers.

---

# 8. Discovery Protocol

## Look closer. Question more. Understand deeper.

Discovery Protocol is the broader philosophy and structured discovery approach informing this project.

It is concerned with understanding patterns across information, behaviour, systems and human experience.

Rather than immediately accepting an explanation, model or established way of doing something, Discovery Protocol encourages investigation of the underlying conditions, relationships and processes.

### Core principles

**1. Structured discovery**

Break down complex subjects into identifiable components, relationships, patterns and processes.

**2. Context before conclusions**

Information should be examined in context. Individual facts, observations and events do not necessarily explain the wider system.

**3. Question established assumptions**

Existing theories, frameworks, models and technologies are useful tools, but should remain open to examination.

**4. Multiple perspectives**

Different disciplines and approaches can provide different views of the same subject.

No single model should automatically be treated as the complete representation of reality.

**5. Pattern mapping**

Identify relationships and recurring patterns across information rather than relying solely on isolated observations.

**6. Practical application**

Discovery should lead to something that can be explored, tested, applied and refined.

**7. Collaborative discovery**

Knowledge develops through investigation, discussion, testing and the contribution of different perspectives.

### Lens Lock and Castle Tower

Two concepts help explain an important Discovery Protocol principle.

- **Lens Lock:** When someone becomes so committed to one framework, theory or perspective that they begin treating it as the entire explanation.
- **Castle Tower:** Each discipline, theory, model or framework provides a different window through which to examine the world. Each can reveal something useful, but none necessarily provides the complete view.

The principle is:

*Models, theories and frameworks are tools for understanding reality. They are not reality itself.*

### Discovery process

The practical approach follows:

**Discover → Learn → Apply → Refine**

This means investigating a subject, developing an understanding, applying what has been learned and refining that understanding through experience and further discovery.

### Discovery Protocol and technology development

Applied to this project, Discovery Protocol provides the reasoning process behind the architectural investigation.

Instead of accepting that AI knowledge systems must follow one dominant technical approach, the project examines the assumptions, identifies inefficiencies, investigates alternatives and tests whether another architecture can achieve the required outcome.

The same principles apply to technology, education, systems design, communication and other areas of discovery.

**Discovery Protocol is not a claim that one framework or methodology explains everything. It is an approach to investigating, understanding and improving how things work.**

---

## 9. Research and Future Development

The wider project provides an environment for investigating:

- Alternative knowledge representation methods.
- Lightweight specialised AI architectures.
- Taxonomy-driven retrieval.
- Structured database integration.
- Human-directed learning and refinement.
- Local hardware deployment.
- Hybrid mainstream and specialised AI systems.
- Computational efficiency and performance.
- Reusable architecture across different knowledge domains.
- Quality assurance, confidence controls and responsible knowledge handling.

Future development should be evidence-led.

Each proposed improvement should be evaluated against the existing implementation, tested in isolation where appropriate, and assessed for its actual benefits and trade-offs.

The project does not assume that structured retrieval replaces every application of vector search, neural networks or large language models.

It investigates where simpler, more transparent and resource-efficient approaches may be sufficient.

---

## 10. Project Objective

The long-term objective is to explore and demonstrate alternative ways of developing specialised AI capabilities using modern software engineering and structured knowledge architecture.

The central proposition is:

**Do not make computationally intensive systems solve problems that can be solved more directly through appropriate data structures, relationships and software design.**

Use advanced mathematics and machine learning where they provide genuine value.

Use structured data, conventional programming and efficient database architecture where those methods are more appropriate.

The aim is not to make AI less capable.

It is to make AI development more considered, accessible, efficient and appropriate to the problem.

---

### Project Identity

**Small Language Model Development**

An exploration of lightweight, specialised and hybrid AI architectures.

**Guided by Discovery Protocol**

*Look closer. Question more. Understand deeper.*

Repository: [DiscoveryProtocol/maraeai](https://github.com/DiscoveryProtocol/maraeai)