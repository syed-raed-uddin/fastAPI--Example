"""add rem columns

Revision ID: ce1a50ef58cb
Revises: eaef1733cb86
Create Date: 2026-12-30 03:30:39.364856

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = 'ce1a50ef58cb'
down_revision: Union[str, Sequence[str], None] = 'eaef1733cb86'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade():
    op.add_column("post",sa.Column('published',sa.Boolean,nullable=False,server_default='True'))
    op.add_column("post",sa.Column('created_at',sa.TIMESTAMP(timezone=True),nullable=False,server_default=sa.text('NOW()')))
    pass


def downgrade():
    op.drop_column('post','created_at')
    op.drop_column('post','published')
    pass
