import asyncio
from app.models.manifest import PathwayManifest, MagicianTask, FibonroseTrustModel, LanguagePreference
from app.core.orchestrator import MagiciancoreOrchestrator

async def main():
    orchestrator = MagiciancoreOrchestrator()

    # Define a sample pathway manifest
    manifest = PathwayManifest(
        manifest_id="mf-001",
        user_id="deaf-user-123",
        pathway_type="VOC_REHAB",
        current_stage="IDEA",
        goals=["Build an accessible e-commerce platform", "Secure funding from SBA"],
        tasks=[
            MagicianTask(
                task_id="task-1",
                job_id="mf-001",
                role="VisionToIdeaMagician",
                input_data={"vision_prompt": "An ASL-first shopping app for the Deaf community."}
            ),
            MagicianTask(
                task_id="task-2",
                job_id="mf-001",
                role="ProposalMagician",
                input_data={"target_agency": "SBA", "idea_data": {
                    "name": "DeafShop",
                    "summary": "ASL-first e-commerce.",
                    "problem": "Accessibility gaps in online shopping.",
                    "solution": "Video-based product reviews in ASL."
                }}
            ),
            MagicianTask(
                task_id="task-3",
                job_id="mf-001",
                role="DeveloperMagician",
                input_data={
                    "idea_data": {"name": "DeafShop", "summary": "ASL-first e-commerce."},
                    "proposal_result": {"target_agency": "SBA", "approved": True}
                }
            )
        ],
        language_prefs=[LanguagePreference.ASL, LanguagePreference.CAPTIONS],
        trust_model=FibonroseTrustModel(
            trust_score=0.95,
            reputation="High",
            last_verified="2025-08-13",
            verified_by=["DeafAUTH", "Fibonrose"]
        ),
        autonomous_deployment=True
    )

    print("--- Starting Magiciancore Demo ---")
    await orchestrator.execute_pathway(manifest)
    print("--- Demo Completed ---")

if __name__ == "__main__":
    asyncio.run(main())
