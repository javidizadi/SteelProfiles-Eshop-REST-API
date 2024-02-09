"""change order_status type

Revision ID: b5750bbeaf5f
Revises: ed21bb9c4ed0
Create Date: 2024-02-09 23:45:44.714959

"""
from typing import Sequence, Union

from alembic import op

# revision identifiers, used by Alembic.
revision: str = "b5750bbeaf5f"
down_revision: Union[str, None] = "ed21bb9c4ed0"
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    q = """
        ALTER TYPE "order_status" RENAME TO "order_status_old";
        CREATE TYPE "order_status"
            AS ENUM('Paid','NotPaid','WaitForConfirm','Canceled');
        ALTER TABLE "order"
            DROP COLUMN "order_status",
            ADD COLUMN "order_status" "order_status" NOT NULL;
        ALTER TABLE "custom_order"
            DROP COLUMN "order_status",
            ADD COLUMN "order_status" "order_status" NOT NULL;
        DROP TYPE "order_status_old";
    """
    op.execute(q)


def downgrade() -> None:
    q = """
        ALTER TYPE "order_status" RENAME TO "order_status_old";
        CREATE TYPE "order_status"
            AS ENUM('Delivered','Pending','Canceled');
        ALTER TABLE "order"
            DROP COLUMN "order_status",
            ADD COLUMN "order_status" "order_status" NOT NULL;
        ALTER TABLE "custom_order"
            DROP COLUMN "order_status",
            ADD COLUMN "order_status" "order_status" NOT NULL;
        DROP TYPE "order_status_old";
    """
    op.execute(q)
