"""
Convert CSV files to Parquet for faster loading
Parquet is 5-10x faster to load and uses less memory
"""
import pandas as pd
import os
import gc

script_dir = os.path.dirname(os.path.abspath(__file__))

print("🔄 Converting CSV files to Parquet format...")
print("   This will make app startup much faster!\n")

# Convert main medicine database
csv1 = os.path.join(script_dir, 'all_medicine databased.csv')
parquet1 = os.path.join(script_dir, 'all_medicine_database.parquet')

if os.path.exists(csv1):
    print(f"📄 Reading {csv1}...")
    # Read in very small chunks and save incrementally
    chunk_size = 10000
    first_chunk = True
    total_rows = 0
    
    for i, chunk in enumerate(pd.read_csv(csv1, low_memory=True, chunksize=chunk_size, 
                                           dtype=str)):  # Read all as string to avoid type issues
        total_rows += len(chunk)
        print(f"   Processing chunk {i+1} ({total_rows} rows)...")
        
        if first_chunk:
            # Write first chunk (creates file)
            chunk.to_parquet(parquet1, index=False, compression='snappy')
            first_chunk = False
        else:
            # Append to existing parquet (read, concat, write)
            existing = pd.read_parquet(parquet1)
            combined = pd.concat([existing, chunk], ignore_index=True)
            combined.to_parquet(parquet1, index=False, compression='snappy')
            del existing, combined
        
        del chunk
        gc.collect()
    
    print(f"   ✅ Saved {total_rows} medicines to Parquet")
    
    # Show size comparison
    csv_size = os.path.getsize(csv1) / (1024*1024)
    parquet_size = os.path.getsize(parquet1) / (1024*1024)
    print(f"   CSV size: {csv_size:.1f} MB")
    print(f"   Parquet size: {parquet_size:.1f} MB\n")
else:
    print(f"⚠️ {csv1} not found")

# Convert second dataset
csv2 = os.path.join(script_dir, 'medicine_dataset.csv')
parquet2 = os.path.join(script_dir, 'medicine_dataset.parquet')

if os.path.exists(csv2):
    print(f"📄 Reading {csv2}...")
    df2 = pd.read_csv(csv2, low_memory=True)
    print(f"   ✅ Loaded {len(df2)} records")
    
    print(f"💾 Saving to {parquet2}...")
    df2.to_parquet(parquet2, index=False, compression='snappy')
    
    csv_size = os.path.getsize(csv2) / (1024*1024)
    parquet_size = os.path.getsize(parquet2) / (1024*1024)
    print(f"   CSV size: {csv_size:.1f} MB")
    print(f"   Parquet size: {parquet_size:.1f} MB")
    print(f"   Compression: {(1 - parquet_size/csv_size)*100:.1f}% smaller\n")
else:
    print(f"⚠️ {csv2} not found")

print("✅ Conversion complete!")
print("   Now run 'python app.py' - it will load from Parquet automatically")
