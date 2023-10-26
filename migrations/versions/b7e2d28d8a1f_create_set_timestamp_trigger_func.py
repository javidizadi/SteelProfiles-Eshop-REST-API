"""create trigger_set_timestamp func

Revision ID: b7e2d28d8a1f
Revises: 
Create Date: 2023-10-26 18:22:24.016164

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = 'b7e2d28d8a1f'
down_revision: Union[str, None] = None
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    q = '''
CREATE OR REPLACE FUNCTION trigger_set_timestamp()
RETURNS TRIGGER AS $$
BEGIN
NEW.updated_at = NOW();
RETURN NEW;
END;
$$ LANGUAGE plpgsql;
    '''
    op.execute(q)


def downgrade() -> None:
    q = '''
DROP FUNCTION trigger_set_timestamp;
    '''
    op.execute(q)
