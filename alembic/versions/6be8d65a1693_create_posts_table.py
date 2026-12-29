"""create posts table

Revision ID: 6be8d65a1693
Revises: 
Create Date: 2026-12-30 00:57:31.692820

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '6be8d65a1693'
down_revision: Union[str, Sequence[str], None] = None
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade():
    op.create_table('post',sa.Column('id',sa.Integer(),nullable=False,primary_key=True),
                    sa.Column('content',sa.String,nullable=False))
    
    pass


def downgrade():
    op.drop_column('post')
    pass
