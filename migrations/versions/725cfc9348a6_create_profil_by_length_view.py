"""create profil_by_length_view

Revision ID: 725cfc9348a6
Revises: eb00c052c69f
Create Date: 2023-11-25 23:30:08.716305

"""
from typing import Sequence, Union

from alembic import op

from database.base_class import get_table_name as tbl
from models.profil_specs import ProfilSpecByLength
from models.views.profil_view import ProfilByLengthView

# revision identifiers, used by Alembic.
revision: str = "725cfc9348a6"
down_revision: Union[str, None] = "eb00c052c69f"
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    q = f"""
    CREATE OR REPLACE VIEW
{tbl(ProfilByLengthView)} (
    product_id,
    provider,
    description,
    price_by_one_kg_rial,
    thickness_mm,
    length_cm,
    width_cm,
    linear_density_kg_m
) AS
SELECT
  product.id,
  provider.name,
  product.description,
  product.price_rial,
  specs.thickness_mm,
  specs.length_cm,
  specs.width_cm,
  specs.linear_density_kg_m
FROM
  product
  JOIN {tbl(ProfilSpecByLength)} AS specs
    ON specs.product_id = product.id
  JOIN provider ON product.provider_id = provider.id
ORDER BY provider ASC;
    """
    op.execute(q)


def downgrade() -> None:
    op.execute(
        f"""
    DROP VIEW IF EXISTS {tbl(ProfilByLengthView)};
    """
    )
