from typing import List, Optional, Union
from pydantic import BaseModel, Field, ValidationError, HttpUrl

class PerfilUsuario(BaseModel):
    username: str = Field(pattern= r"^[a-z0-9_]{3,20}$")
    biografia: Optional[str] = Field(default= None, max_length=200)
    redes_sociales: Optional[List[Union[HttpUrl, str]]] = Field(default=None)
    
if __name__ == "__main__":
    try:
        pu1 = PerfilUsuario(username= "Juan", biografia= "X"*201, redes_sociales= ["juancito"])
    except ValidationError as err:
        print(err)