from pydantic import BaseModel, AnyUrl, Field, ValidationError
from typing import Annotated,Optional,Union


class PerfilUsuario(BaseModel):
    username:Annotated[str , Field(pattern = r"^[a-z0-9_]{3,20}$")]
    biografia:Optional [Annotated[str, Field(max_length=200)]] = None
    redes_sociales: Optional[list[str | AnyUrl]]= None

def main():

    try:
        perfil = PerfilUsuario(
            username="lucadelpino",
            redes_sociales=["ig", "https://www.instagram.com/luca_del_pino05/?utm_source=ig_web_button_share_sheet"]
        )
        print("exito:\n", perfil)
    except ValidationError as e:
        print(e)

    try:
        perfil = PerfilUsuario(
            username="LucaDelPino",
            redes_sociales=["ig", "https://www.instagram.com/luca_del_pino05/?utm_source=ig_web_button_share_sheet"]
        )
        print("falla:\n")
    except ValidationError as e:
        print(e)

if __name__ == "__main__":
    main()