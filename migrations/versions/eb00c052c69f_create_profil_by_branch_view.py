"""create profil_by_branch_view

Revision ID: eb00c052c69f
Revises: 8066f57e492f
Create Date: 2023-11-24 22:39:08.147388

"""
from typing import Sequence, Union

from alembic import op

from database.base_class import get_table_name
from models.views.profil_view import ProfilByBranchView

# revision identifiers, used by Alembic.
revision: str = "eb00c052c69f"
down_revision: Union[str, None] = "8066f57e492f"
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    q = f"""
    CREATE OR REPLACE VIEW
{get_table_name(ProfilByBranchView)} (
    product_id,
    provider,
    description,
    price_by_branch_rial,
    thickness_mm,
    length_cm,
    width_cm,
    branch_length_m,
    branch_mass_kg
) AS
SELECT
  product.id,
  provider.name,
  product.description,
  product.price_rial,
  specs.thickness_mm,
  specs.length_cm,
  specs.width_cm,
  specs.branch_length_m,
  specs.branch_mass_kg
FROM
  product
  JOIN profil_spec_by_branch AS specs ON specs.product_id = product.id
  JOIN provider ON product.provider_id = provider.id
ORDER BY provider ASC;
    """
    op.execute(q)


def downgrade() -> None:
    op.execute(
        f"""
    DROP VIEW IF EXISTS {get_table_name(ProfilByBranchView)};
    """
    )
