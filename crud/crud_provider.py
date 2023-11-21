from crud.base import CRUDBase
from models.provider import Provider
from schemas.provider import ProviderCreate, ProviderUpdate


class CRUDProvider(CRUDBase[Provider, ProviderCreate, ProviderUpdate]):
    pass


provider = CRUDProvider(Provider)
