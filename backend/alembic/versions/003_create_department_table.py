"""Create departments table migration

Revision ID: 003_create_department_table
Revises: 002_create_user_table
Create Date: 2026-07-26

"""
from alembic import op
import sqlalchemy as sa

# revision identifiers, used by Alembic.
revision = '003_create_department_table'
down_revision = '002_create_user_table'
branch_labels = None
depends_on = None

def upgrade() -> None:
    op.create_table(
        'departments',
        sa.Column('id', sa.String(length=36), nullable=False),
        sa.Column('college_id', sa.String(length=36), nullable=False),
        sa.Column('name', sa.String(length=255), nullable=False),
        sa.Column('code', sa.String(length=50), nullable=False),
        sa.Column('description', sa.Text(), nullable=True),
        sa.Column('head_of_department', sa.String(length=255), nullable=True),
        sa.Column('status', sa.String(length=20), nullable=False, server_default='active'),
        sa.Column('created_at', sa.DateTime(), nullable=False, server_default=sa.text('NOW()')),
        sa.Column('updated_at', sa.DateTime(), nullable=False, server_default=sa.text('NOW()')),
        sa.ForeignKeyConstraint(['college_id'], ['colleges.id'], ondelete='CASCADE'),
        sa.PrimaryKeyConstraint('id')
    )
    op.create_index('ix_departments_id', 'departments', ['id'], unique=False)
    op.create_index('ix_departments_college_id', 'departments', ['college_id'], unique=False)
    op.create_index('ix_departments_code', 'departments', ['code'], unique=False)
    op.create_index('ix_departments_status', 'departments', ['status'], unique=False)
    op.create_index('ix_departments_college_code', 'departments', ['college_id', 'code'], unique=True)
    op.create_index('ix_departments_college_status', 'departments', ['college_id', 'status'], unique=False)

def downgrade() -> None:
    op.drop_index('ix_departments_college_status', table_name='departments')
    op.drop_index('ix_departments_college_code', table_name='departments')
    op.drop_index('ix_departments_status', table_name='departments')
    op.drop_index('ix_departments_code', table_name='departments')
    op.drop_index('ix_departments_college_id', table_name='departments')
    op.drop_index('ix_departments_id', table_name='departments')
    op.drop_table('departments')
