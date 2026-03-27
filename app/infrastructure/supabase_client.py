import os
from typing import Dict, Any
from supabase import create_client, Client

class SupabaseClient:
    def __init__(self):
        self.url = os.environ.get("SUPABASE_URL")
        self.key = os.environ.get("SUPABASE_KEY")
        self.client: Client = None
        if self.url and self.key:
             self.client = create_client(self.url, self.key)

    async def log_task_activity(self, task_id: str, job_id: str, magician_role: str, status: str, output: Dict[str, Any]):
        """Logs task progress and output to Supabase for persistence."""
        if not self.client:
            print(f"[SupabaseMock] Logging activity for task {task_id}: {status}")
            return

        data = {
            "task_id": task_id,
            "job_id": job_id,
            "magician_role": magician_role,
            "status": status,
            "output": output,
            "timestamp": "now()"
        }
        try:
             self.client.table("magician_logs").insert(data).execute()
        except Exception as e:
             print(f"[SupabaseError] Failed to log task activity: {str(e)}")
