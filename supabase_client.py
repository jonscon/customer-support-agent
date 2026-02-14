"""Supabase client for data persistence."""
from supabase import create_client, Client
from dotenv import load_dotenv
import os
from typing import Dict

load_dotenv()

def get_supabase_client() -> Client:
    """
    Initialize and return Supabase client.
    
    Returns:
        Supabase client instance
        
    Raises:
        ValueError: If SUPABASE_URL or SUPABASE_API_KEY are not set
    """
    supabase_url = os.getenv("SUPABASE_URL")
    supabase_key = os.getenv("SUPABASE_API_KEY")
    
    if not supabase_url or not supabase_key:
        raise ValueError("SUPABASE_URL and SUPABASE_API_KEY must be set in environment")
    
    return create_client(supabase_url, supabase_key)

def upsert_to_supabase(payload: Dict, table_name: str = "jonathan_test") -> Dict:
    """
    Upsert call data to Supabase.
    
    Args:
        payload: Dictionary with case_id, case_type, intent, summary, disposition, transcript
        table_name: Name of the Supabase table (default: "jonathan_test")
        
    Returns:
        Response data from Supabase
        
    Raises:
        ValueError: If Supabase credentials are not configured
    """
    client = get_supabase_client()
    response = client.table(table_name).upsert(payload).execute()
    return response.data

