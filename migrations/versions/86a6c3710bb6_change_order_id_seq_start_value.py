"""change order_id seq start value

Revision ID: 86a6c3710bb6
Revises: 7f2f133a79fd
Create Date: 2023-12-23 01:44:30.003248

"""
from typing import Sequence, Union

from alembic import op

# revision identifiers, used by Alembic.
revision: str = "86a6c3710bb6"
down_revision: Union[str, None] = "7f2f133a79fd"
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    op.execute('ALTER SEQUENCE "order_id_seq" START 10000 RESTART 10000;')


def downgrade() -> None:
    op.execute('ALTER SEQUENCE "order_id_seq" START 0 RESTART 0;')
