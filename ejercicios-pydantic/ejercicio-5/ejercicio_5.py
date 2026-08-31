from pydantic import BaseModel, Field, HttpUrl
from typing import Optional

class PerfilUsuario(BaseModel):
    username: str = Field(pattern = r"^[a-z0-9_]{3,20}$")
    biografia: Optional[str] = Field(max_length=200, default=None)
    redes_sociales: Optional[list[str | HttpUrl]] = None

#perfil = PerfilUsuario(username="belen2026", biografia="biografia", redes_sociales=["instagram: @belen", "facebook: @belen"])
perfil = PerfilUsuario(username="belen2026", biografia="biografia", redes_sociales=["https://instagram.com", "https://facebook"])
print(perfil)
