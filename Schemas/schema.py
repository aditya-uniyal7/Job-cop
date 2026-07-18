from pydantic import BaseModel, Field


class ResumeSkills(BaseModel):
    name: str = ""
    email: str = ""
    phone: str = ""

    skills: list[str] = Field(default_factory=list)
    education: list[str] = Field(default_factory=list)
    certifications: list[str] = Field(default_factory=list)
    projects: list[str] = Field(default_factory=list)