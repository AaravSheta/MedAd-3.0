<<<<<<< HEAD
"""MedAd Pinecone Vector Database Integration"""

import os
from typing import List, Dict, Optional
import numpy as np

=======
"""
MedAd Pinecone Vector Database Integration
===========================================
Uses Pinecone for scalable vector search of medicine data.

Setup:
1. Create account at https://www.pinecone.io/
2. Create an index named 'medad-medicines' with dimension 384 (MiniLM-L6-v2)
3. Set environment variables:
   - PINECONE_API_KEY: Your Pinecone API key
   - PINECONE_ENVIRONMENT: Your Pinecone environment (e.g., 'gcp-starter')
"""

import os
from typing import List, Dict, Optional, Tuple
import numpy as np

# Pinecone client
>>>>>>> ee1af51 (Deploy Med AD to Hugging Face Spaces)
try:
    from pinecone import Pinecone, ServerlessSpec
    PINECONE_AVAILABLE = True
except ImportError:
    PINECONE_AVAILABLE = False
<<<<<<< HEAD

PINECONE_API_KEY = os.getenv('PINECONE_API_KEY', '')
PINECONE_INDEX_NAME = os.getenv('PINECONE_INDEX_NAME', 'medad-medicines')
EMBEDDING_DIMENSION = 384

=======
    print("⚠️ Pinecone not installed. Run: pip install pinecone-client")

# Configuration
PINECONE_API_KEY = os.getenv('PINECONE_API_KEY', '')
PINECONE_INDEX_NAME = os.getenv('PINECONE_INDEX_NAME', 'medad-medicines')
EMBEDDING_DIMENSION = 384  # MiniLM-L6-v2 dimension

# Global Pinecone client and index
>>>>>>> ee1af51 (Deploy Med AD to Hugging Face Spaces)
pc = None
index = None


def init_pinecone() -> bool:
    """Initialize Pinecone client and connect to index"""
    global pc, index
    
<<<<<<< HEAD
    if not PINECONE_AVAILABLE or not PINECONE_API_KEY:
        return False
    
    try:
        pc = Pinecone(api_key=PINECONE_API_KEY)
        existing_indexes = [idx.name for idx in pc.list_indexes()]
        
        if PINECONE_INDEX_NAME not in existing_indexes:
=======
    if not PINECONE_AVAILABLE:
        print("❌ Pinecone library not installed")
        return False
    
    if not PINECONE_API_KEY:
        print("❌ PINECONE_API_KEY not set in environment variables")
        return False
    
    try:
        # Initialize Pinecone client (new API v3+)
        pc = Pinecone(api_key=PINECONE_API_KEY)
        
        # Check if index exists
        existing_indexes = [idx.name for idx in pc.list_indexes()]
        
        if PINECONE_INDEX_NAME not in existing_indexes:
            print(f"📦 Creating Pinecone index '{PINECONE_INDEX_NAME}'...")
>>>>>>> ee1af51 (Deploy Med AD to Hugging Face Spaces)
            pc.create_index(
                name=PINECONE_INDEX_NAME,
                dimension=EMBEDDING_DIMENSION,
                metric='cosine',
<<<<<<< HEAD
                spec=ServerlessSpec(cloud='aws', region='us-east-1')
            )
        
        index = pc.Index(PINECONE_INDEX_NAME)
        return True
        
    except Exception:
=======
                spec=ServerlessSpec(
                    cloud='aws',
                    region='us-east-1'
                )
            )
            print(f"✅ Created index '{PINECONE_INDEX_NAME}'")
        
        # Connect to index
        index = pc.Index(PINECONE_INDEX_NAME)
        stats = index.describe_index_stats()
        print(f"✅ Connected to Pinecone index '{PINECONE_INDEX_NAME}'")
        print(f"   📊 Total vectors: {stats.total_vector_count:,}")
        return True
        
    except Exception as e:
        print(f"❌ Pinecone initialization failed: {e}")
>>>>>>> ee1af51 (Deploy Med AD to Hugging Face Spaces)
        return False


def upsert_medicines(df, model, batch_size: int = 100) -> int:
<<<<<<< HEAD
    """Upload medicine data to Pinecone with embeddings"""
    if index is None or df is None or df.empty:
=======
    """
    Upload medicine data to Pinecone with embeddings.
    
    Args:
        df: DataFrame with medicine data
        model: SentenceTransformer model for creating embeddings
        batch_size: Number of vectors per batch
    
    Returns:
        Number of vectors uploaded
    """
    if index is None:
        print("❌ Pinecone not initialized")
        return 0
    
    if df is None or df.empty:
        print("❌ No medicine data to upload")
>>>>>>> ee1af51 (Deploy Med AD to Hugging Face Spaces)
        return 0
    
    try:
        total_uploaded = 0
        total_medicines = len(df)
        
        print(f"🔄 Uploading {total_medicines:,} medicines to Pinecone...")
        
        # Process in batches
        for i in range(0, total_medicines, batch_size):
            batch_df = df.iloc[i:i + batch_size]
            
            # Create embeddings for batch
            texts = batch_df['combined_use'].astype(str).tolist()
            embeddings = model.encode(texts, show_progress_bar=False)
            
            # Prepare vectors for Pinecone
            vectors = []
            for j, (idx, row) in enumerate(batch_df.iterrows()):
                vector_id = f"med_{idx}"
                embedding = embeddings[j].tolist()
                
                # Store medicine metadata
                metadata = {
                    'name': str(row.get('Medicine Name', row.get('name', 'Unknown')))[:500],
                    'use': str(row.get('Use', row.get('Uses', '')))[:1000],
                    'composition': str(row.get('Composition', ''))[:500],
                    'therapeutic_class': str(row.get('Therapeutic Class', ''))[:200],
                    'side_effects': str(row.get('Side Effects', row.get('Side_effects', '')))[:500],
                    'manufacturer': str(row.get('Manufacturer', ''))[:200],
                    'original_index': int(idx)
                }
                
                vectors.append({
                    'id': vector_id,
                    'values': embedding,
                    'metadata': metadata
                })
            
            # Upsert batch to Pinecone with retry logic
            max_retries = 3
            for attempt in range(max_retries):
                try:
                    index.upsert(vectors=vectors)
                    break
                except Exception as retry_error:
                    if attempt < max_retries - 1:
                        import time
                        wait_time = (attempt + 1) * 5
                        print(f"   ⚠️ Retry {attempt + 1}/{max_retries} in {wait_time}s...")
                        time.sleep(wait_time)
                    else:
                        raise retry_error
            
            total_uploaded += len(vectors)
            
            if (i + batch_size) % 500 == 0 or (i + batch_size) >= total_medicines:
                print(f"   📤 Uploaded {total_uploaded:,}/{total_medicines:,} medicines")
        
        print(f"✅ Successfully uploaded {total_uploaded:,} medicines to Pinecone")
        return total_uploaded
        
    except Exception as e:
        print(f"❌ Error uploading to Pinecone: {e}")
        return 0


def search_medicines(query: str, model, top_k: int = 20, 
                     filter_dict: Optional[Dict] = None) -> List[Dict]:
    """
    Search for medicines in Pinecone using semantic similarity.
    
    Args:
        query: User's symptom or medicine query
        model: SentenceTransformer model for creating query embedding
        top_k: Number of results to return
        filter_dict: Optional metadata filters
    
    Returns:
        List of matching medicines with scores and metadata
    """
    if index is None:
        print("❌ Pinecone not initialized")
        return []
    
    try:
        # Create query embedding
        query_embedding = model.encode([query])[0].tolist()
        
        # Search Pinecone
        results = index.query(
            vector=query_embedding,
            top_k=top_k,
            include_metadata=True,
            filter=filter_dict
        )
        
        # Format results
        medicines = []
        for match in results.matches:
            medicine = {
                'id': match.id,
                'score': float(match.score),
                'Medicine Name': match.metadata.get('name', 'Unknown'),
                'Use': match.metadata.get('use', ''),
                'Composition': match.metadata.get('composition', ''),
                'Therapeutic Class': match.metadata.get('therapeutic_class', ''),
                'Side Effects': match.metadata.get('side_effects', ''),
                'Manufacturer': match.metadata.get('manufacturer', ''),
                'original_index': match.metadata.get('original_index', -1)
            }
            medicines.append(medicine)
        
        return medicines
        
    except Exception as e:
        print(f"❌ Pinecone search error: {e}")
        return []


def delete_all_vectors() -> bool:
    """Delete all vectors from the index (for re-indexing)"""
    if index is None:
        return False
    
    try:
        index.delete(delete_all=True)
        print("✅ Deleted all vectors from Pinecone index")
        return True
    except Exception as e:
        print(f"❌ Error deleting vectors: {e}")
        return False


def get_index_stats() -> Optional[Dict]:
    """Get Pinecone index statistics"""
    if index is None:
        return None
    
    try:
        stats = index.describe_index_stats()
        return {
            'total_vectors': stats.total_vector_count,
            'dimension': stats.dimension,
            'namespaces': dict(stats.namespaces) if stats.namespaces else {}
        }
    except Exception as e:
        print(f"❌ Error getting stats: {e}")
        return None


# Hybrid search combining Pinecone + TF-IDF
def hybrid_search(query: str, model, tfidf_results: List[int], 
                  df, top_k: int = 15) -> List[Dict]:
    """
    Combine Pinecone semantic search with TF-IDF results for best accuracy.
    
    Args:
        query: User's query
        model: SentenceTransformer model
        tfidf_results: List of indices from TF-IDF search
        df: Original DataFrame for fallback
        top_k: Number of results
    
    Returns:
        Combined and re-ranked results
    """
    # Get Pinecone results
    pinecone_results = search_medicines(query, model, top_k=top_k * 2)
    
    # Create score dictionary
    combined_scores = {}
    
    # Add Pinecone results (semantic similarity)
    for result in pinecone_results:
        idx = result.get('original_index', -1)
        if idx >= 0:
            combined_scores[idx] = {
                'pinecone_score': result['score'],
                'tfidf_score': 0,
                'data': result
            }
    
    # Boost TF-IDF matches
    for rank, idx in enumerate(tfidf_results[:top_k]):
        tfidf_score = 1.0 - (rank / top_k)  # Higher rank = higher score
        if idx in combined_scores:
            combined_scores[idx]['tfidf_score'] = tfidf_score
        else:
            # Add TF-IDF result not in Pinecone
            if df is not None and idx < len(df):
                row = df.iloc[idx]
                combined_scores[idx] = {
                    'pinecone_score': 0,
                    'tfidf_score': tfidf_score,
                    'data': {
                        'Medicine Name': str(row.get('Medicine Name', row.get('name', 'Unknown'))),
                        'Use': str(row.get('Use', row.get('Uses', ''))),
                        'Composition': str(row.get('Composition', '')),
                        'Therapeutic Class': str(row.get('Therapeutic Class', '')),
                        'Side Effects': str(row.get('Side Effects', row.get('Side_effects', ''))),
                        'Manufacturer': str(row.get('Manufacturer', '')),
                        'original_index': idx
                    }
                }
    
    # Calculate combined score (weighted average)
    for idx in combined_scores:
        p_score = combined_scores[idx]['pinecone_score']
        t_score = combined_scores[idx]['tfidf_score']
        # Weight semantic search higher (0.7) than TF-IDF (0.3)
        combined_scores[idx]['final_score'] = (p_score * 0.7) + (t_score * 0.3)
    
    # Sort by final score
    sorted_results = sorted(
        combined_scores.items(),
        key=lambda x: x[1]['final_score'],
        reverse=True
    )[:top_k]
    
    # Return formatted results
    return [item[1]['data'] for item in sorted_results]
