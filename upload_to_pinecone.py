"""
Upload Medicine Data to Pinecone
=================================
Run this script once to populate your Pinecone vector database.

Usage:
    1. Set environment variables:
       export PINECONE_API_KEY="your-api-key"
    
    2. Run the script:
       python upload_to_pinecone.py

This will:
- Load your medicine CSV data
- Create embeddings using MiniLM-L6-v2
- Upload all medicines to Pinecone vector database
"""

import os
import sys
import pandas as pd
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

def main():
    print("=" * 60)
    print("  MedAd - Upload Medicine Data to Pinecone")
    print("=" * 60)
    
    # Check for API key
    if not os.getenv('PINECONE_API_KEY'):
        print("\n❌ ERROR: PINECONE_API_KEY not set!")
        print("\nTo fix this:")
        print("  1. Sign up at https://www.pinecone.io/")
        print("  2. Get your API key from the console")
        print("  3. Set it in your environment:")
        print("     export PINECONE_API_KEY='your-api-key'")
        print("\n  Or add it to your .env file:")
        print("     PINECONE_API_KEY=your-api-key")
        sys.exit(1)
    
    # Import Pinecone module
    try:
        from pinecone_db import init_pinecone, upsert_medicines, get_index_stats
    except ImportError as e:
        print(f"\n❌ Import error: {e}")
        print("Make sure pinecone-client is installed:")
        print("  pip install pinecone-client")
        sys.exit(1)
    
    # Load SentenceTransformer
    try:
        from sentence_transformers import SentenceTransformer
        print("\n🔄 Loading MiniLM-L6-v2 model...")
        model = SentenceTransformer('sentence-transformers/all-MiniLM-L6-v2')
        print("✅ Model loaded successfully")
    except ImportError:
        print("\n❌ sentence-transformers not installed!")
        print("Run: pip install sentence-transformers")
        sys.exit(1)
    
    # Initialize Pinecone
    print("\n🔄 Connecting to Pinecone...")
    if not init_pinecone():
        print("❌ Failed to connect to Pinecone")
        sys.exit(1)
    
    # Load medicine data from both databases
    print("\n🔄 Loading medicine data...")
    csv_files = ['medicine_dataset.csv', 'all_medicine databased.csv']
    all_dfs = []
    
    for csv_file in csv_files:
        if os.path.exists(csv_file):
            try:
                temp_df = pd.read_csv(csv_file, encoding='utf-8', on_bad_lines='skip')
                print(f"✅ Loaded {len(temp_df):,} medicines from {csv_file}")
                all_dfs.append(temp_df)
            except Exception as e:
                print(f"⚠️ Error loading {csv_file}: {e}")
    
    if not all_dfs:
        print("❌ No medicine data found!")
        print("Please ensure medicine_dataset.csv or 'all_medicine databased.csv' exists")
        sys.exit(1)
    
    # Combine all dataframes
    df = pd.concat(all_dfs, ignore_index=True)
    print(f"\n📊 Total combined: {len(df):,} medicines")
    
    # Prepare combined_use column if not exists
    if 'combined_use' not in df.columns:
        print("🔄 Creating combined_use column...")
        df['combined_use'] = ''
        
        # Combine relevant columns
        text_columns = ['Use', 'Uses', 'Composition', 'Medicine Name', 'name', 
                       'Therapeutic Class', 'Side Effects', 'Side_effects']
        
        for col in text_columns:
            if col in df.columns:
                df['combined_use'] = df['combined_use'] + ' ' + df[col].fillna('').astype(str)
        
        df['combined_use'] = df['combined_use'].str.strip().str.lower()
    
    # Show sample
    print(f"\n📋 Sample medicine: {df.iloc[0].get('Medicine Name', df.iloc[0].get('name', 'Unknown'))}")
    
    # Ask for confirmation
    print(f"\n⚠️  About to upload {len(df):,} medicines to Pinecone.")
    response = input("Continue? (y/n): ").strip().lower()
    
    if response != 'y':
        print("❌ Upload cancelled")
        sys.exit(0)
    
    # Upload to Pinecone
    print("\n" + "=" * 60)
    uploaded = upsert_medicines(df, model, batch_size=100)
    
    if uploaded > 0:
        print("\n" + "=" * 60)
        print(f"  ✅ SUCCESS: Uploaded {uploaded:,} medicines to Pinecone!")
        print("=" * 60)
        
        # Show stats
        stats = get_index_stats()
        if stats:
            print(f"\n📊 Index Statistics:")
            print(f"   Total vectors: {stats['total_vectors']:,}")
            print(f"   Dimension: {stats['dimension']}")
    else:
        print("\n❌ Upload failed. Check the errors above.")
        sys.exit(1)


if __name__ == '__main__':
    main()
