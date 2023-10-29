"""enable update trigger orders tbl

Revision ID: 6c57505c525e
Revises: b497a049dc01
Create Date: 2023-10-29 03:29:47.142272

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = 'be9d7539a556'
down_revision: Union[str, None] = '6c57505c525e'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    q = '''
CREATE TRIGGER set_timestamp
BEFORE UPDATE ON custom_orders
FOR EACH ROW
EXECUTE FUNCTION trigger_set_timestamp();
    '''
    op.execute(q)


def downgrade() -> None:
    q = '''
DROP TRIGGER IF EXISTS set_timestamp ON custom_orders;
    '''
    op.execute(q)
