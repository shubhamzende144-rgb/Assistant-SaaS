"""Create colleges table migration

Revision ID: 001_create_college_table
Revises: 
Create Date: 2026-07-26 19:50:00.000000

"""
from typing import Sequence, Union
from alembic import op
import sqlalchemy as sa

revision: str = '001_create_college_table'
down_revision: Union[str, None] = None
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None

def upgrade() -> None:
    op.create_table(
        'colleges',
        sa.Column('id', sa.String(length=36), nullable=False, primary_key=True),
        sa.Column('name', sa.String(length=255), nullable=False),
        sa.Column('slug', sa.String(length=100), nullable=False),
        sa.Column('website', sa.Text(), nullable=True),
        sa.Column('official_email', sa.String(length=255), nullable=True),
        sa.Column('phone', sa.String(length=50), nullable=True),
        sa.Column('logo_url', sa.Text(), nullable=True),
        sa.Column('address', sa.Text(), nullable=True),
        sa.Column('city', sa.String(length=100), nullable=True),
        sa.Column('state', sa.String(length=100), nullable=True),
        sa.Column('country', sa.String(length=100), nullable=True),
        sa.Column('timezone', sa.String(length=50), server_default='UTC', nullable=True),
        sa.Column('status', sa.String(length=20), server_default='active', nullable=False),
        sa.Column('created_at', sa.DateTime(), nullable=False),
        sa.Column('updated_at', sa.DateTime(), nullable=False),
        sa.UniqueConstraint('slug', name='uq_colleges_slug'),
        sa.UniqueConstraint('official_email', name='uq_colleges_official_email'),
    )
    op.create_index('ix_colleges_slug', 'colleges', ['slug'], unique=True)
    op.create_index('ix_colleges_official_email', 'colleges', ['official_email'], unique=True)
    op.create_index('ix_colleges_status', 'colleges', ['status'])
    op.create_index('ix_colleges_status_name', 'colleges', ['status', 'name'])

def downgrade() -> None:
    op.drop_index('ix_colleges_status_name', table_name='colleges')
    op.drop_index('ix_colleges_status', table_name='colleges')
    op.drop_index('ix_colleges_official_email', table_name='colleges')
    op.drop_index('ix_colleges_slug', table_name='colleges')
    op.drop_table('colleges')
