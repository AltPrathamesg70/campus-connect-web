import os
from pathlib import Path
from dotenv import load_dotenv
from supabase import create_client, Client

# Always load the backend's .env file, even when Uvicorn is started from a
# different working directory.
load_dotenv(Path(__file__).resolve().parents[1] / ".env")

SUPABASE_URL: str = os.getenv("SUPABASE_URL", "").strip()
# Prefer a server-only secret key so this backend can safely access its own
# data even when Row Level Security is enabled. The publishable/legacy keys
# remain supported for the workshop's RLS-disabled setup.
SUPABASE_KEY: str = (
    os.getenv("SUPABASE_SECRET_KEY")
    or os.getenv("SUPABASE_KEY")
    or os.getenv("SUPABASE_PUBLISHABLE_KEY")
    or ""
).strip()

if not SUPABASE_URL or not SUPABASE_KEY:
    print("\n" + "=" * 60)
    print("⚠️  MISSING SUPABASE CREDENTIALS in backend/.env")
    print("Please set SUPABASE_URL and SUPABASE_KEY to connect to your database.")
    print("=" * 60 + "\n")

# Initialize the Supabase Client
# If credentials are not yet set, we use dummy values to avoid crashing at startup
supabase: Client = create_client(
    SUPABASE_URL or "https://placeholder.supabase.co",
    SUPABASE_KEY or "placeholder-key"
)

print("Supabase client initialized successfully.")
