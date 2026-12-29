"""add Foreign key to post table

Revision ID: eaef1733cb86
Revises: 72408eb85240
Create Date: 2026-12-30 03:12:46.234509

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = 'eaef1733cb86'
down_revision: Union[str, Sequence[str], None] = '72408eb85240'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade():
    op.add_column('post',sa.Column('owner_id',sa.Integer(),nullable=False))
    op.create_foreign_key('post_user_fk',source_table="post",referent_table="users",local_cols=['owner_id'],remote_cols=['id'],ondelete="CASCADE")
    pass


def downgrade():
    op.drop_constraint("post_user_fk",table_name='post')
    op.drop_column('post','owner_id')
    pass
