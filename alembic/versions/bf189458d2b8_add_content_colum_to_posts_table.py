"""add content colum to posts table

Revision ID: bf189458d2b8
Revises: 17cfc645f906
Create Date: 2026-01-22 17:13:54.534230

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = 'bf189458d2b8'
down_revision: Union[str, Sequence[str], None] = '17cfc645f906'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    op.add_column("posts", sa.Column("content", sa.String(), nullable=False))
    pass


def downgrade() -> None:
    """Downgrade schema."""
    op.drop_column("posts", "content")
    pass
