"""
ETL Configuration Settings

Central configuration file for ETL pipeline constants and settings.
"""
import os

# Database Connection Settings
SERRATUS_DB_CONFIG = {
    'database': 'summary',
    'host': 'serratus-aurora-20210406.cluster-ro-ccz9y6yshbls.us-east-1.rds.amazonaws.com',
    'user': 'public_reader',
    'password': 'serratus',
    'port': '5432'
}

# File Paths
CACHE_BASE_DIR = "/mnt/graphdata"
SQL_CACHE_DIR = os.path.join(CACHE_BASE_DIR, "query_cache", "sql")
NEO4J_CACHE_DIR = os.path.join(CACHE_BASE_DIR, "query_cache", "neo4j")

# Dask Settings
DASK_BLOCKSIZE = "1MB"  # Approximates 10k-100k rows for Neo4j batch processing
DASK_DTYPE = "string"

# Neo4j Batch Processing
NEO4J_BATCH_SIZE = 10000
NEO4J_PARALLEL_PROCESSING = True
NEO4J_RETRIES = 0

# WWF Terrestrial Ecoregions Biome Mapping
WWF_BIOME_NAMES = {
    'WWF_TEW_BIOME_01': 'Tropical & Subtropical Moist Broadleaf Forests',
    'WWF_TEW_BIOME_02': 'Tropical & Subtropical Dry Broadleaf Forests',
    'WWF_TEW_BIOME_03': 'Tropical & Subtropical Coniferous Forests',
    'WWF_TEW_BIOME_04': 'Temperate Broadleaf & Mixed Forests',
    'WWF_TEW_BIOME_05': 'Temperate Conifer Forests',
    'WWF_TEW_BIOME_06': 'Boreal Forests/Taiga',
    'WWF_TEW_BIOME_07': 'Tropical & Subtropical Grasslands, Savannas & Shrublands',
    'WWF_TEW_BIOME_08': 'Temperate Grasslands, Savannas & Shrublands',
    'WWF_TEW_BIOME_09': 'Flooded Grasslands & Savannas',
    'WWF_TEW_BIOME_10': 'Montane Grasslands & Shrublands',
    'WWF_TEW_BIOME_11': 'Tundra',
    'WWF_TEW_BIOME_12': 'Mediterranean Forests, Woodlands & Scrub',
    'WWF_TEW_BIOME_13': 'Deserts & Xeric Shrublands',
    'WWF_TEW_BIOME_14': 'Mangroves',
    'WWF_TEW_BIOME_98': 'Ocean',
    'WWF_TEW_BIOME_99': 'Ocean',
}
