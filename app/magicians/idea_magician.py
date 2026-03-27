from typing import Dict, Any, List
from app.magicians.base import BaseMagician
from app.models.manifest import MagicianTask, IdeaJustification

class VisionToIdeaMagician(BaseMagician):
    def __init__(self):
        super().__init__("VisionToIdeaMagician")

    async def process(self, task: MagicianTask) -> Dict[str, Any]:
        """Convert a vision prompt or image data into a structured idea."""
        vision_input = task.input_data.get("vision_prompt") or task.input_data.get("image_url")
        if not vision_input:
             raise ValueError("Vision prompt or image URL is required for VisionToIdeaMagician.")

        # In a real scenario, this would call an AI SDK (e.g., GPT-4V or Gemini)
        print(f"[{self.role}] Processing vision: {vision_input[:50]}...")

        # Mock structured idea output
        return {
            "idea_id": "idea-101",
            "name": "Deaf-First CRM",
            "summary": "A CRM platform optimized for ASL-based communication and automated captioning.",
            "problem": "Traditional CRMs lack accessibility for Deaf business owners.",
            "solution": "Integrated video-to-text and ASL-first user interface."
        }

class ProposalMagician(BaseMagician):
    def __init__(self):
        super().__init__("ProposalMagician")

    async def process(self, task: MagicianTask) -> Dict[str, Any]:
        """Convert a structured idea into a justified proposal for specific agencies."""
        idea_data = task.input_data.get("idea_data")
        target_agency = task.input_data.get("target_agency") # SBA, VOC_REHAB, WORKFORCE

        if not idea_data or not target_agency:
            raise ValueError("Idea data and target agency are required for ProposalMagician.")

        print(f"[{self.role}] Generating justified proposal for {target_agency}...")

        # Mock justified proposal output in Markdown
        proposal_md = f"""
# Justified Proposal: {idea_data['name']}
## Target Agency: {target_agency}

**Executive Summary:**
{idea_data['summary']}

**Problem Statement:**
{idea_data['problem']}

**Proposed Solution:**
{idea_data['solution']}

**Agency Alignment:**
This project aligns with {target_agency} goals for economic empowerment and workforce inclusion.
"""
        return {
            "justified_proposal_md": proposal_md,
            "submission_ready": True,
            "target_agency": target_agency
        }
