from models.profil_specification import ProfilSpec
from schemas.profil_specification import (ProfileSpecificationCreate,
                                          ProfileSpecificationUpdate)

from .base import CRUDBase


class CRUDProfilSpcefication(
    CRUDBase[
        ProfilSpec, ProfileSpecificationCreate, ProfileSpecificationUpdate
    ]
):
    pass


profil_specification = CRUDProfilSpcefication(ProfilSpec)
