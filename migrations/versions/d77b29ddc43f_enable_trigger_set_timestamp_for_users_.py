"""enable trigger_set_timestamp for users table

Revision ID: d77b29ddc43f
Revises: 1decdd240d6f
Create Date: 2023-10-26 19:55:30.509315

"""
from typing import Sequence, Union

from alembic import op


# revision identifiers, used by Alembic.
revision: str = 'd77b29ddc43f'
down_revision: Union[str, None] = '1decdd240d6f'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    q = '''
CREATE TRIGGER set_timestamp
BEFORE UPDATE ON users
FOR EACH ROW
EXECUTE FUNCTION trigger_set_timestamp();
    '''
    op.execute(q)


def downgrade() -> None:
    q = '''
DROP TRIGGER IF EXISTS set_timestamp ON users;
    '''
    op.execute(q)
