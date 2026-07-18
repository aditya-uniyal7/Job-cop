from pydantic import BaseModel,Field
class Jobdesc(BaseModel):
        Title:str=""
        Company:str=""
        location:str=""

        required_skills:list[str]=Field(default_factory=list)

        experience:str=""
        qualification:str=""

