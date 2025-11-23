import os
from supabase import create_client, Client
from datetime import datetime

SUPABASE_URL = os.getenv("https://wtcbmiddyefuxogimxjc.supabase.co")
SUPABASE_KEY = os.getenv("eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJpc3MiOiJzdXBhYmFzZSIsInJlZiI6Ind0Y2JtaWRkeWVmdXhvZ2lteGpjIiwicm9sZSI6ImFub24iLCJpYXQiOjE3NjM5MDAzNDcsImV4cCI6MjA3OTQ3NjM0N30.rBRPUxfRJwpKVglOFmzKHs2r_xTFuBcKfIQadfGymYA")
_table = "interactions"

def get_client() -> Client:
    if SUPABASE_URL and SUPABASE_KEY:
        return create_client(SUPABASE_URL, SUPABASE_KEY)
    return None

def save_interaction(query: str, results: dict, user_session: str = "anon"):
    sb = get_client()
    if sb:
        data = {
            "query": query,
            "results_meta": {k: len(v) if isinstance(v, list) else 0 for k, v in results.items()},
            "timestamp": datetime.utcnow().isoformat(),
            "session": user_session
        }
        try:
            sb.table(_table).insert(data).execute()
        except Exception as e:
            print("Supabase erro:", e)

def recent_interactions(limit: int = 10):
    sb = get_client()
    if sb:
        try:
            res = sb.table(_table).select("*").order("timestamp", desc=True).limit(limit).execute()
            return res.data or []
        except Exception as e:
            print("Supabase erro:", e)
    return []