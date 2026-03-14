from pydantic import BaseModel, Field

class CategoryBase(BaseModel):
    name:str = Field(..., min_length=5, max_length=200,
                     description="Category name")
    slug:str = Field(..., min_length=5,max_length=200,
                     description="URL-friendly category name")
    
class CategoryCreate(CategoryBase):
    pass

class CetegoryResponse(CategoryBase):
    id:int = Field(...,description="unique Category id")

    class Config:
        form_attributes = True
