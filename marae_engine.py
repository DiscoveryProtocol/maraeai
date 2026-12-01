import sqlite3
import json
import re
from typing import List, Dict, Tuple

# ============================================================
# LAYER 1: DATA & SCHEMA LAYER (SQLite)
# ============================================================

def init_database(db_path: str = "marae_knowledge.db") -> sqlite3.Connection:
    """Initialize SQLite database with schema and sample data."""
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()
    
    # Create tables
    cursor.executescript("""
        -- Entities table: stores Marae, Iwi, Hapū, Waka records
        CREATE TABLE IF NOT EXISTS entities (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            type TEXT NOT NULL CHECK(type IN ('Marae', 'Iwi', 'Hapū', 'Waka', 'Maunga', 'Awa')),
            description TEXT,
            region TEXT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        );
        
        -- Taxonomy relationships (hierarchical: Waka → Iwi → Hapū → Marae)
        CREATE TABLE IF NOT EXISTS taxonomy (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            parent_id INTEGER,
            child_id INTEGER,
            relationship_type TEXT NOT NULL,
            FOREIGN KEY (parent_id) REFERENCES entities(id),
            FOREIGN KEY (child_id) REFERENCES entities(id)
        );
        
        -- Keywords table: searchable terms linked to entities
        CREATE TABLE IF NOT EXISTS keywords (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            entity_id INTEGER NOT NULL,
            keyword TEXT NOT NULL,
            category TEXT DEFAULT 'general',
            FOREIGN KEY (entity_id) REFERENCES entities(id)
        );
        
        -- Weights table: numerical scores for keyword matching
        CREATE TABLE IF NOT EXISTS weights (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            keyword_id INTEGER NOT NULL,
            weight REAL NOT NULL DEFAULT 1.0,
            updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (keyword_id) REFERENCES keywords(id)
        );
        
        -- Feedback log: track human corrections
        CREATE TABLE IF NOT EXISTS feedback_log (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            query_text TEXT NOT NULL,
            predicted_entity_id INTEGER,
            correct_entity_id INTEGER,
            adjustment REAL NOT NULL,
            timestamp TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        );
    """)
    
    conn.commit()
    return conn


def load_sample_data(conn: sqlite3.Connection):
    """Load sample Māori knowledge base data."""
    cursor = conn.cursor()
    
    # Check if data already exists
    cursor.execute("SELECT COUNT(*) FROM entities")
    if cursor.fetchone()[0] > 0:
        print("Sample data already loaded. Skipping.")
        return
    
    # Insert sample entities
    entities = [
        ("Te Tii Waitangi Marae", "Marae", "Historic marae near Paihia, site of Treaty signings", "Northland"),
        ("Ngāpuhi", "Iwi", "Large iwi from Northland region", "Northland"),
        ("Ngāti Rāhiri", "Hapū", "Hapū of Ngāpuhi iwi", "Northland"),
        ("Māhuhu-ki-te-rangi", "Waka", "Ancestral waka that arrived in Aotearoa", None),
        ("Taranaki Maunga", "Maunga", "Sacred mountain in Taranaki region", "Taranaki"),
        ("Waikato River", "Awa", "Longest river in New Zealand", "Waikato"),
        ("Waikato-Tainui", "Iwi", "Major iwi along Waikato River", "Waikato"),
        ("Ngāti Mahuta", "Hapū", "Hapū of Waikato-Tainui", "Waikato"),
        ("Tūrangawaewae Marae", "Marae", "Principal marae of Kīngitanga movement", "Waikato"),
    ]
    
    cursor.executemany(
        "INSERT INTO entities (name, type, description, region) VALUES (?, ?, ?, ?)",
        entities
    )
    
    # Get entity IDs for relationships
    cursor.execute("SELECT id, name FROM entities")
    entity_map = {name: eid for eid, name in cursor.fetchall()}
    
    # Insert taxonomy relationships
    taxonomy_relations = [
        (entity_map["Māhuhu-ki-te-rangi"], entity_map["Ngāpuhi"], "waka_to_iwi"),
        (entity_map["Ngāpuhi"], entity_map["Ngāti Rāhiri"], "iwi_to_hapu"),
        (entity_map["Ngāti Rāhiri"], entity_map["Te Tii Waitangi Marae"], "hapu_to_marae"),
        (entity_map["Waikato-Tainui"], entity_map["Ngāti Mahuta"], "iwi_to_hapu"),
        (entity_map["Ngāti Mahuta"], entity_map["Tūrangawaewae Marae"], "hapu_to_marae"),
    ]
    
    cursor.executemany(
        "INSERT INTO taxonomy (parent_id, child_id, relationship_type) VALUES (?, ?, ?)",
        taxonomy_relations
    )
    
    # Insert keywords with categories
    keywords_data = [
        # Te Tii Waitangi Marae
        (entity_map["Te Tii Waitangi Marae"], "waitangi", "place"),
        (entity_map["Te Tii Waitangi Marae"], "treaty", "historical"),
        (entity_map["Te Tii Waitangi Marae"], "paihia", "location"),
        (entity_map["Te Tii Waitangi Marae"], "te tii", "name"),
        
        # Ngāpuhi
        (entity_map["Ngāpuhi"], "ngapuhi", "tribe"),
        (entity_map["Ngāpuhi"], "northland", "region"),
        (entity_map["Ngāpuhi"], "hongōika", "leader"),
        
        # Ngāti Rāhiri
        (entity_map["Ngāti Rāhiri"], "rahiri", "tribe"),
        (entity_map["Ngāti Rāhiri"], "ngati rahiri", "full_name"),
        
        # Māhuhu-ki-te-rangi
        (entity_map["Māhuhu-ki-te-rangi"], "mahuhu", "waka"),
        (entity_map["Māhuhu-ki-te-rangi"], "ancestral canoe", "type"),
        
        # Taranaki Maunga
        (entity_map["Taranaki Maunga"], "taranaki", "mountain"),
        (entity_map["Taranaki Maunga"], "mountain", "type"),
        (entity_map["Taranaki Maunga"], "sacred", "significance"),
        
        # Waikato River
        (entity_map["Waikato River"], "waikato", "river"),
        (entity_map["Waikato River"], "river", "type"),
        (entity_map["Waikato River"], "longest", "attribute"),
        
        # Waikato-Tainui
        (entity_map["Waikato-Tainui"], "waikato tainui", "tribe"),
        (entity_map["Waikato-Tainui"], "kingitanga", "movement"),
        
        # Ngāti Mahuta
        (entity_map["Ngāti Mahuta"], "mahuta", "tribe"),
        (entity_map["Ngāti Mahuta"], "ngati mahuta", "full_name"),
        
        # Tūrangawaewae Marae
        (entity_map["Tūrangawaewae Marae"], "turangawaewae", "place"),
        (entity_map["Tūrangawaewae Marae"], "kingitanga", "movement"),
        (entity_map["Tūrangawaewae Marae"], "principal", "status"),
    ]
    
    cursor.executemany(
        "INSERT INTO keywords (entity_id, keyword, category) VALUES (?, ?, ?)",
        keywords_data
    )
    
    # Initialize weights (all start at 1.0)
    cursor.execute("SELECT id FROM keywords")
    keyword_ids = [row[0] for row in cursor.fetchall()]
    
    weights_data = [(kid, 1.0) for kid in keyword_ids]
    cursor.executemany(
        "INSERT INTO weights (keyword_id, weight) VALUES (?, ?)",
        weights_data
    )
    
    conn.commit()
    print(f"✓ Loaded {len(entities)} entities, {len(taxonomy_relations)} relationships, {len(keywords_data)} keywords")


# ============================================================
# LAYER 2: INPUT CLEANER & TOKENIZER
# ============================================================

STOP_WORDS = {'the', 'is', 'are', 'was', 'were', 'a', 'an', 'and', 'or', 'but', 
              'in', 'on', 'at', 'to', 'for', 'of', 'with', 'by', 'about', 'who',
              'what', 'where', 'when', 'how', 'which', 'can', 'do', 'does'}

def clean_and_tokenize(user_input: str) -> List[str]:
    """Clean input text and extract meaningful keywords."""
    # Lowercase
    text = user_input.lower().strip()
    
    # Remove punctuation except hyphens and macrons (keep Māori diacritics)
    text = re.sub(r'[^\w\s\-āēīōū]', ' ', text)
    
    # Split into tokens
    tokens = text.split()
    
    # Remove stop words and short tokens (< 2 chars)
    cleaned_tokens = [t for t in tokens if t not in STOP_WORDS and len(t) >= 2]
    
    # Also capture multi-word phrases (bigrams) from original cleaned text
    bigrams = []
    for i in range(len(cleaned_tokens) - 1):
        bigram = f"{cleaned_tokens[i]} {cleaned_tokens[i+1]}"
        bigrams.append(bigram)
    
    # Combine single tokens and bigrams
    all_terms = cleaned_tokens + bigrams
    
    return list(set(all_terms))  # Remove duplicates


# ============================================================
# LAYER 3: WEIGHT TABLE & ACCUMULATOR ENGINE
# ============================================================

def accumulate_scores(conn: sqlite3.Connection, search_terms: List[str]) -> List[Tuple[int, str, float]]:
    """Look up keywords and accumulate weighted scores for each entity."""
    cursor = conn.cursor()
    
    # Dictionary to accumulate scores: {entity_id: total_score}
    entity_scores = {}
    
    for term in search_terms:
        # Find matching keywords (exact match or partial)
        cursor.execute("""
            SELECT k.entity_id, w.weight, k.keyword
            FROM keywords k
            JOIN weights w ON k.id = w.keyword_id
            WHERE k.keyword = ? OR k.keyword LIKE ?
        """, (term, f"%{term}%"))
        
        matches = cursor.fetchall()
        
        for entity_id, weight, matched_keyword in matches:
            if entity_id not in entity_scores:
                entity_scores[entity_id] = 0.0
            entity_scores[entity_id] += weight
    
    # Convert to sorted list (highest score first)
    scored_entities = []
    for entity_id, score in entity_scores.items():
        cursor.execute("SELECT name, type FROM entities WHERE id = ?", (entity_id,))
        result = cursor.fetchone()
        if result:
            name, entity_type = result
            scored_entities.append((entity_id, name, score))
    
    # Sort by score descending
    scored_entities.sort(key=lambda x: x[2], reverse=True)
    
    return scored_entities


# ============================================================
# LAYER 4: CONFIDENCE GATES & OUTPUT FORMATTER
# ============================================================

CONFIDENCE_THRESHOLD = 2.0  # Minimum score to return an answer
TIE_THRESHOLD = 0.5  # If top two scores are within this, flag as tie

def format_response(scored_entities: List[Tuple[int, str, float]], 
                   search_terms: List[str],
                   conn: sqlite3.Connection) -> Dict:
    """Apply confidence gates and format final response."""
    
    if not scored_entities:
        return {
            "status": "no_match",
            "message": "No matching entities found.",
            "query_terms": search_terms,
            "suggestion": "Try using more specific terms like place names or iwi names."
        }
    
    top_entity_id, top_name, top_score = scored_entities[0]
    
    # Gate 1: Confidence check
    if top_score < CONFIDENCE_THRESHOLD:
        return {
            "status": "low_confidence",
            "message": f"Found '{top_name}' but confidence is low (score: {top_score:.1f}).",
            "query_terms": search_terms,
            "top_matches": [{"id": eid, "name": name, "score": score} 
                           for eid, name, score in scored_entities[:3]],
            "suggestion": "Can you provide more specific details?"
        }
    
    # Gate 2: Tie detection
    if len(scored_entities) > 1:
        second_score = scored_entities[1][2]
        if abs(top_score - second_score) < TIE_THRESHOLD:
            return {
                "status": "tie_detected",
                "message": f"Multiple strong matches found. Top: '{top_name}'.",
                "query_terms": search_terms,
                "top_matches": [{"id": eid, "name": name, "score": score} 
                               for eid, name, score in scored_entities[:3]],
                "suggestion": "Please clarify which one you're looking for."
            }
    
    # Success: Get full entity details
    cursor = conn.cursor()
    cursor.execute("""
        SELECT e.name, e.type, e.description, e.region
        FROM entities e
        WHERE e.id = ?
    """, (top_entity_id,))
    
    entity_data = cursor.fetchone()
    if not entity_data:
        return {"status": "error", "message": "Database error retrieving entity."}
    
    name, entity_type, description, region = entity_data
    
    # Get taxonomy chain (ancestors)
    cursor.execute("""
        SELECT parent.name, parent.type
        FROM taxonomy t
        JOIN entities parent ON t.parent_id = parent.id
        WHERE t.child_id = ?
        ORDER BY t.relationship_type
    """, (top_entity_id,))
    
    ancestors = cursor.fetchall()
    
    # Build response
    response = {
        "status": "success",
        "confidence_score": round(top_score, 2),
        "result": {
            "name": name,
            "type": entity_type,
            "description": description,
            "region": region,
            "hierarchy": [{"name": anc_name, "type": anc_type} 
                         for anc_name, anc_type in ancestors]
        },
        "query_terms": search_terms,
        "alternative_matches": [{"id": eid, "name": n, "score": round(s, 2)} 
                                for eid, n, s in scored_entities[1:3]]
    }
    
    return response


# ============================================================
# LAYER 5: HUMAN-IN-THE-LOOP FEEDBACK
# ============================================================

def provide_feedback(conn: sqlite3.Connection, 
                    query_text: str,
                    predicted_entity_id: int,
                    correct_entity_id: int,
                    adjustment: float = 5.0):
    """Update weights based on human correction."""
    cursor = conn.cursor()
    
    # Log the feedback
    cursor.execute("""
        INSERT INTO feedback_log (query_text, predicted_entity_id, correct_entity_id, adjustment)
        VALUES (?, ?, ?, ?)
    """, (query_text, predicted_entity_id, correct_entity_id, adjustment))
    
    # Get keywords associated with the CORRECT entity
    cursor.execute("""
        SELECT k.id, k.keyword
        FROM keywords k
        WHERE k.entity_id = ?
    """, (correct_entity_id,))
    
    correct_keywords = cursor.fetchall()
    
    # Increase weights for correct entity's keywords
    for keyword_id, keyword in correct_keywords:
        cursor.execute("""
            UPDATE weights 
            SET weight = weight + ?, updated_at = CURRENT_TIMESTAMP
            WHERE keyword_id = ?
        """, (adjustment, keyword_id))
    
    # Optionally decrease weights for incorrectly predicted entity
    if predicted_entity_id != correct_entity_id:
        cursor.execute("""
            SELECT k.id
            FROM keywords k
            WHERE k.entity_id = ?
        """, (predicted_entity_id,))
        
        incorrect_keywords = cursor.fetchall()
        for keyword_id, in incorrect_keywords:
            cursor.execute("""
                UPDATE weights 
                SET weight = MAX(0.1, weight - ?), updated_at = CURRENT_TIMESTAMP
                WHERE keyword_id = ?
            """, (adjustment * 0.5, keyword_id))  # Smaller penalty
    
    conn.commit()
    print(f"✓ Feedback recorded. Adjusted weights by {adjustment:+.1f}")


# ============================================================
# MAIN QUERY FUNCTION (End-to-End Pipeline)
# ============================================================

def query_knowledge_base(conn: sqlite3.Connection, user_input: str) -> Dict:
    """Complete pipeline: Clean → Accumulate → Gate → Format."""
    
    # Step 1: Clean and tokenize
    search_terms = clean_and_tokenize(user_input)
    print(f"\n🔍 Search terms extracted: {search_terms}")
    
    # Step 2: Accumulate scores
    scored_entities = accumulate_scores(conn, search_terms)
    print(f"📊 Found {len(scored_entities)} potential matches")
    
    # Step 3 & 4: Apply gates and format
    response = format_response(scored_entities, search_terms, conn)
    
    return response


# ============================================================
# CLI INTERFACE
# ============================================================

def main():
    """Interactive command-line interface."""
    print("=" * 60)
    print("🏛️  MARAE KNOWLEDGE ENGINE")
    print("=" * 60)
    print("\nInitializing database...")
    
    # Initialize DB and load sample data
    conn = init_database()
    load_sample_data(conn)
    
    print("\n✅ Ready! Type your queries below.")
    print("   Commands: 'quit' to exit, 'help' for examples\n")
    
    while True:
        try:
            user_input = input("❓ Query: ").strip()
            
            if not user_input:
                continue
            
            if user_input.lower() == 'quit':
                print("\n👋 Goodbye!")
                conn.close()
                break
            
            if user_input.lower() == 'help':
                print("\n📝 Example queries:")
                print("   - 'Tell me about Waitangi'")
                print("   - 'What is Ngāpuhi?'")
                print("   - 'Where is Taranaki mountain?'")
                print("   - 'Waikato river information'")
                print("   - 'Kingitanga marae'\n")
                continue
            
            # Run query
            response = query_knowledge_base(conn, user_input)
            
            # Display results
            print("\n" + "=" * 60)
            print(f"Status: {response['status'].upper()}")
            print(f"Message: {response['message']}")
            
            if response['status'] == 'success':
                result = response['result']
                print(f"\n📍 Name: {result['name']}")
                print(f"🏷️  Type: {result['type']}")
                print(f"📖 Description: {result['description']}")
                print(f"🗺️  Region: {result['region']}")
                
                if result['hierarchy']:
                    print(f"\n🔗 Hierarchy:")
                    for item in result['hierarchy']:
                        print(f"   └─ {item['name']} ({item['type']})")
                
                print(f"\n🎯 Confidence: {response['confidence_score']}")
                
                # Ask for feedback
                feedback = input("\n✅ Was this correct? (y/n/correct_id): ").strip().lower()
                if feedback == 'n':
                    correct_id = input("Enter correct entity ID (or 0 to skip): ").strip()
                    try:
                        correct_id = int(correct_id)
                        if correct_id > 0:
                            # Get predicted entity ID from alternatives or assume top match
                            provide_feedback(conn, user_input, 
                                           response['result'].get('id', 0), 
                                           correct_id)
                    except ValueError:
                        pass
                elif feedback == 'y':
                    print("✓ Great! No adjustment needed.\n")
            
            elif response['status'] in ['low_confidence', 'tie_detected']:
                print("\n💡 Suggestions:")
                print(f"   {response['suggestion']}")
                if 'top_matches' in response:
                    print("\nTop matches:")
                    for match in response['top_matches']:
                        print(f"   - {match['name']} (score: {match['score']:.1f})")
            
            print("=" * 60 + "\n")
            
        except KeyboardInterrupt:
            print("\n\n👋 Goodbye!")
            conn.close()
            break
        except Exception as e:
            print(f"\n❌ Error: {str(e)}\n")


if __name__ == "__main__":
    main()