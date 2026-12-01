"""add password reset token fields to users

Revision ID: f2dfc2039a44
Revises: aee99e3e4188
Create Date: 2026-11-30 18:48:21.623828

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = 'f2dfc2039a44'
down_revision: Union[str, Sequence[str], None] = 'aee99e3e4188'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    op.add_column(
        'users',
        sa.Column('reset_token_hash', sa.String(length=64), nullable=True)
    )
    op.add_column(
        'users',
        sa.Column(
            'reset_token_expires_at',
            sa.DateTime(timezone=True),
            nullable=True
        )
    )


def downgrade() -> None:
    op.drop_column('users', 'reset_token_expires_at')
    op.drop_column('users', 'reset_token_hash')
