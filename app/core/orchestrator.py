from typing import List, Dict, Any, Optional
from app.models.manifest import PathwayManifest, MagicianTask
from app.magicians.idea_magician import VisionToIdeaMagician, ProposalMagician
from app.magicians.build_magician import DeveloperMagician
from app.magicians.ecosystem_magician import EcosystemMagician
from app.services.orchestration import GithubActionsService, TaskadeService
from app.infrastructure.supabase_client import SupabaseClient

class MagiciancoreOrchestrator:
    def __init__(self):
        self.supabase = SupabaseClient()
        self.github = GithubActionsService()
        self.taskade = TaskadeService()
        self.magicians = {
            "VisionToIdeaMagician": VisionToIdeaMagician(),
            "ProposalMagician": ProposalMagician(),
            "DeveloperMagician": DeveloperMagician(),
            "GrowthMagician": EcosystemMagician("GrowthMagician"),
            "OpsMagician": EcosystemMagician("OpsMagician")
        }

    async def execute_pathway(self, manifest: PathwayManifest):
        """Executes a full lifecycle pathway as defined in the manifest."""
        print(f"[Orchestrator] Starting pathway {manifest.manifest_id} for user {manifest.user_id}...")

        # Initial logging
        await self.supabase.log_task_activity(
            "pathway_start", manifest.manifest_id, "Controller", "STARTING", {"manifest": manifest.dict()}
        )

        # Setup Taskade workspace initially
        await self.taskade.create_workspace(f"Project: {manifest.manifest_id}", manifest.goals)

        # Process each task sequentially based on dependencies (simplified here)
        for task in manifest.tasks:
            await self.process_task(task, manifest.manifest_id)

    async def process_task(self, task: MagicianTask, job_id: str):
        """Handles single task execution using the appropriate magician and logs activity."""
        magician = self.magicians.get(task.role)
        if not magician:
            print(f"[Orchestrator] Error: Magician {task.role} not found.")
            return

        try:
             # Log starting status
             await self.supabase.log_task_activity(task.task_id, job_id, task.role, "PROCESSING", {})

             # Execute task
             result = await magician.run_job(task)

             # Log completion and trigger side effects
             await self.supabase.log_task_activity(task.task_id, job_id, task.role, "COMPLETED", result)

             # Trigger GitHub Action if the task requires deployment or workspace generation
             if task.role == "VisionToIdeaMagician":
                  await self.github.trigger_workflow("Generate Workspace", {"idea_id": result.get("idea_id")})

        except Exception as e:
             await self.supabase.log_task_activity(task.task_id, job_id, task.role, "FAILED", {"error": str(e)})
             print(f"[Orchestrator] Task {task.task_id} failed: {str(e)}")
