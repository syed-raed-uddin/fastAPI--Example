"""add title column to post table

Revision ID: 79cc5fab4b7f
Revises: 6be8d65a1693
Create Date: 2026-12-30 01:52:55.070561

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '79cc5fab4b7f'
down_revision: Union[str, Sequence[str], None] = '6be8d65a1693'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade():
    op.add_column("post",sa.Column('title',sa.String,nullable=False))
    pass


def downgrade() -> None:
    op.drop_column('post','title')
    pass
