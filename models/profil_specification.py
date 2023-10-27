from sqlalchemy import NUMERIC, Column, ForeignKey, Integer
from sqlalchemy.orm import relationship
from database.db import TableBase


class ProfilSpec(TableBase):
    __tablename__ = 'profil_specifications'
    id = Column(Integer, primary_key=True, nullable=False, index=True)
    product_id = Column(Integer, ForeignKey('products.id'), nullable=False)
    thickness_mm = Column(NUMERIC(5, 2), nullable=False)
    length_cm = Column(NUMERIC(5, 2), nullable=False)
    width_cm = Column(NUMERIC(5, 2), nullable=False)
    branch_length_m = Column(NUMERIC(5, 2), nullable=False)
    branch_mass_kg = Column(NUMERIC(5, 2), nullable=False)

    product = relationship('Product', back_populates='profil_specifications')
