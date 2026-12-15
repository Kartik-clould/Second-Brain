"""Create notes table

Revision ID: f8f96ce5f6f4
Revises: fb6e626983da
Create Date: 2026-12-13 11:07:58.683167

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = 'f8f96ce5f6f4'
down_revision: Union[str, Sequence[str], None] = 'fb6e626983da'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    op.alter_column(
        'notes',
        'title',
        existing_type=sa.VARCHAR(length=200),
        type_=sa.String(length=255),
        existing_nullable=False
    )

    op.create_index(
        op.f('ix_notes_user_id'),
        'notes',
        ['user_id'],
        unique=False
    )

    op.drop_constraint(
        'notes_user_id_fkey',
        'notes',
        type_='foreignkey'
    )

    op.create_foreign_key(
        'fk_notes_user_id_users',
        'notes',
        'users',
        ['user_id'],
        ['id'],
        ondelete='CASCADE'
    )

def downgrade() -> None:
    op.drop_constraint(
        'fk_notes_user_id_users',
        'notes',
        type_='foreignkey'
    )

    op.create_foreign_key(
        'notes_user_id_fkey',
        'notes',
        'users',
        ['user_id'],
        ['id']
    )

    op.drop_index(
        op.f('ix_notes_user_id'),
        table_name='notes'
    )

    op.alter_column(
        'notes',
        'title',
        existing_type=sa.String(length=255),
        type_=sa.VARCHAR(length=200),
        existing_nullable=False
    )