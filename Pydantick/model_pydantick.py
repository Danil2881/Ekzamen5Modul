from typing import Optional

from pydantic import BaseModel, Field
from typing import Optional

class Movies(BaseModel):
    name : str
    imageUrl : str
    price : int
    description : str
    location : str = Field ( max_length= 3)
    published : bool = True
    genreId : int = 1






