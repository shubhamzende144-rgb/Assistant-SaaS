"""Create courses table migration

Revision ID: 004_create_course_table
Revises: 003_create_department_table
Create Date: 2026-07-27

"""
from alembic import op
import sqlalchemy as sa

# revision identifiers, used by Alembic.
revision = '004_create_course_table'
down_revision = '003_create_department_table'
branch_labels = None
depends_on = None

def upgrade() -> None:
    op.create_table(
        'courses',
        sa.Column('id', sa.String(length=36), nullable=False),
        sa.Column('college_id', sa.String(length=36), nullable=False),
        sa.Column('department_id', sa.String(length=36), nullable=False),
        sa.Column('name', sa.String(length=255), nullable=False),
        sa.Column('code', sa.String(length=50), nullable=False),
        sa.Column('duration_years', sa.Integer(), nullable=False, server_default='4'),
        sa.Column('description', sa.Text(), nullable=True),
        sa.Column('status', sa.String(length=20), nullable=False, server_default='active'),
        sa.Column('created_at', sa.DateTime(), nullable=False, server_default=sa.text('NOW()')),
        sa.Column('updated_at', sa.DateTime(), nullable=False, server_default=sa.text('NOW()')),
        sa.ForeignKeyConstraint(['college_id'], ['colleges.id'], ondelete='CASCADE'),
        sa.ForeignKeyConstraint(['department_id'], ['departments.id'], ondelete='CASCADE'),
        sa.PrimaryKeyConstraint('id')
    )
    op.create_index('ix_courses_id', 'courses', ['id'], unique=False)
    op.create_index('ix_courses_college_id', 'courses', ['college_id'], unique=False)
    op.create_index('ix_courses_department_id', 'courses', ['department_id'], unique=False)
    op.create_index('ix_courses_code', 'courses', ['code'], unique=False)
    op.create_index('ix_courses_status', 'courses', ['status'], unique=False)
    op.create_index('ix_courses_college_code', 'courses', ['college_id', 'code'], unique=True)
    op.create_index('ix_courses_college_dept', 'courses', ['college_id', 'department_id'], unique=False)
    op.create_index('ix_courses_college_status', 'courses', ['college_id', 'status'], unique=False)

def downgrade() -> None:
    op.drop_index('ix_courses_college_status', table_name='courses')
    op.drop_index('ix_courses_college_dept', table_name='courses')
    op.drop_index('ix_courses_college_code', table_name='courses')
    op.drop_index('ix_courses_status', table_name='courses')
    op.drop_index('ix_courses_code', table_name='courses')
    op.drop_index('ix_courses_department_id', table_name='courses')
    op.drop_index('ix_courses_college_id', table_name='courses')
    op.drop_index('ix_courses_id', table_name='courses')
    op.drop_table('courses')
