from enum import Enum
from typing import List, Optional, Dict, Any
from pydantic import BaseModel, Field

class LanguagePreference(str, Enum):
    ASL = "ASL"
    CAPTIONS = "CAPTIONS"
    TEXT = "TEXT"
    VIDEO = "VIDEO"

class FibonroseTrustModel(BaseModel):
    trust_score: float = Field(..., ge=0, le=1)
    reputation: str
    last_verified: str
    verified_by: List[str]

class MagicianTask(BaseModel):
    task_id: str
    job_id: str
    role: str
    input_data: Dict[str, Any]
    output_data: Optional[Dict[str, Any]] = None
    status: str = "PENDING"
    asl_required: bool = True
    captions_required: bool = True
    depends_on: List[str] = []

class PathwayManifest(BaseModel):
    manifest_id: str
    user_id: str
    pathway_type: str  # e.g., VOC_REHAB, SBA, WORKFORCE
    current_stage: str # IDEA, BUILD, GROW, MANAGED
    goals: List[str]
    tasks: List[MagicianTask]
    language_prefs: List[LanguagePreference]
    trust_model: FibonroseTrustModel
    autonomous_deployment: bool = False

class IdeaJustification(BaseModel):
    idea_id: str
    vision: str
    problem_solved: str
    market_research_summary: str
    voc_rehab_alignment: bool
    justified_proposal_md: str
    submission_status: str = "DRAFT" # DRAFT, SUBMITTED, APPROVED, CONDITIONS
