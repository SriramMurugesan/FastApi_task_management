from pydantic import BaseModel

# request body
class Task(BaseModel):
    title:str
    description:str
    priority:int
    completed:bool
# response body

class TaskResponse(BaseModel):
    id:int
    title:str
    description:str
    priority:int
    completed:bool