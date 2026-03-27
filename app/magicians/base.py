from abc import ABC, abstractmethod
from typing import Dict, Any, List
from app.models.manifest import MagicianTask

class BaseMagician(ABC):
    def __init__(self, role: str):
        self.role = role

    @abstractmethod
    async def process(self, task: MagicianTask) -> Dict[str, Any]:
        """Process the task and return the output data."""
        pass

    async def run_job(self, task: MagicianTask):
        """Standard job runner that updates task state and logs."""
        print(f"[{self.role}] Starting task {task.task_id}...")
        try:
            result = await self.process(task)
            task.output_data = result
            task.status = "COMPLETED"
            print(f"[{self.role}] Completed task {task.task_id}.")
            return result
        except Exception as e:
            task.status = "FAILED"
            task.output_data = {"error": str(e)}
            print(f"[{self.role}] Failed task {task.task_id}: {str(e)}")
            raise e
