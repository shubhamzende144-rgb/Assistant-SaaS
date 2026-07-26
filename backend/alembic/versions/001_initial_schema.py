"""Initial complete database schema migration

Revision ID: 001_initial_schema
Revises: 
Create Date: 2026-07-26 12:00:00.000000

"""
from typing import Sequence, Union
from alembic import op
import sqlalchemy as sa

revision: str = '001_initial_schema'
down_revision: Union[str, None] = None
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None

def upgrade() -> None:
    # 1. Colleges
    op.create_table(
        'colleges',
        sa.Column('id', sa.String(), nullable=False, primary_key=True),
        sa.Column('name', sa.String(length=255), nullable=False),
        sa.Column('slug', sa.String(length=100), nullable=False),
        sa.Column('domain', sa.String(length=255), nullable=False),
        sa.Column('city', sa.String(length=100), nullable=True),
        sa.Column('state', sa.String(length=100), nullable=True),
        sa.Column('country', sa.String(length=100), nullable=True),
        sa.Column('logo_url', sa.Text(), nullable=True),
        sa.Column('is_active', sa.Boolean(), server_default='true', nullable=False),
        sa.Column('created_at', sa.DateTime(), nullable=False),
        sa.Column('updated_at', sa.DateTime(), nullable=False),
        sa.UniqueConstraint('slug'),
        sa.UniqueConstraint('domain'),
    )
    op.create_index('ix_colleges_slug', 'colleges', ['slug'])
    op.create_index('ix_colleges_domain', 'colleges', ['domain'])

    # 2. Permissions
    op.create_table(
        'permissions',
        sa.Column('id', sa.String(), nullable=False, primary_key=True),
        sa.Column('name', sa.String(length=100), nullable=False),
        sa.Column('code', sa.String(length=100), nullable=False),
        sa.Column('description', sa.Text(), nullable=True),
        sa.Column('created_at', sa.DateTime(), nullable=False),
        sa.UniqueConstraint('name'),
        sa.UniqueConstraint('code'),
    )
    op.create_index('ix_permissions_code', 'permissions', ['code'])

    # 3. Roles
    op.create_table(
        'roles',
        sa.Column('id', sa.String(), nullable=False, primary_key=True),
        sa.Column('college_id', sa.String(), sa.ForeignKey('colleges.id', ondelete='CASCADE'), nullable=True),
        sa.Column('name', sa.String(length=100), nullable=False),
        sa.Column('role_type', sa.String(length=50), nullable=False),
        sa.Column('created_at', sa.DateTime(), nullable=False),
    )
    op.create_index('ix_roles_college_id', 'roles', ['college_id'])

    # 4. Role Permissions
    op.create_table(
        'role_permissions',
        sa.Column('role_id', sa.String(), sa.ForeignKey('roles.id', ondelete='CASCADE'), primary_key=True),
        sa.Column('permission_id', sa.String(), sa.ForeignKey('permissions.id', ondelete='CASCADE'), primary_key=True),
    )

    # 5. Admins
    op.create_table(
        'admins',
        sa.Column('id', sa.String(), nullable=False, primary_key=True),
        sa.Column('college_id', sa.String(), sa.ForeignKey('colleges.id', ondelete='CASCADE'), nullable=False),
        sa.Column('role_id', sa.String(), sa.ForeignKey('roles.id', ondelete='SET NULL'), nullable=True),
        sa.Column('email', sa.String(length=255), nullable=False),
        sa.Column('hashed_password', sa.String(length=255), nullable=False),
        sa.Column('first_name', sa.String(length=100), nullable=False),
        sa.Column('last_name', sa.String(length=100), nullable=False),
        sa.Column('department', sa.String(length=100), nullable=True),
        sa.Column('is_active', sa.Boolean(), server_default='true', nullable=False),
        sa.Column('created_at', sa.DateTime(), nullable=False),
        sa.Column('updated_at', sa.DateTime(), nullable=False),
        sa.UniqueConstraint('email'),
    )
    op.create_index('ix_admins_college_id', 'admins', ['college_id'])
    op.create_index('ix_admins_email', 'admins', ['email'])
    op.create_index('ix_admins_college_email', 'admins', ['college_id', 'email'])

    # 6. Students
    op.create_table(
        'students',
        sa.Column('id', sa.String(), nullable=False, primary_key=True),
        sa.Column('college_id', sa.String(), sa.ForeignKey('colleges.id', ondelete='CASCADE'), nullable=False),
        sa.Column('role_id', sa.String(), sa.ForeignKey('roles.id', ondelete='SET NULL'), nullable=True),
        sa.Column('student_id_number', sa.String(length=100), nullable=False),
        sa.Column('email', sa.String(length=255), nullable=False),
        sa.Column('hashed_password', sa.String(length=255), nullable=False),
        sa.Column('first_name', sa.String(length=100), nullable=False),
        sa.Column('last_name', sa.String(length=100), nullable=False),
        sa.Column('department', sa.String(length=100), nullable=True),
        sa.Column('enrollment_year', sa.Integer(), nullable=True),
        sa.Column('semester', sa.Integer(), nullable=True),
        sa.Column('is_active', sa.Boolean(), server_default='true', nullable=False),
        sa.Column('created_at', sa.DateTime(), nullable=False),
        sa.Column('updated_at', sa.DateTime(), nullable=False),
        sa.UniqueConstraint('email'),
    )
    op.create_index('ix_students_college_id', 'students', ['college_id'])
    op.create_index('ix_students_email', 'students', ['email'])
    op.create_index('ix_students_student_id_number', 'students', ['student_id_number'])
    op.create_index('ix_students_college_email', 'students', ['college_id', 'email'])
    op.create_index('ix_students_college_student_num', 'students', ['college_id', 'student_id_number'])

    # 7. Documents
    op.create_table(
        'documents',
        sa.Column('id', sa.String(), nullable=False, primary_key=True),
        sa.Column('college_id', sa.String(), sa.ForeignKey('colleges.id', ondelete='CASCADE'), nullable=False),
        sa.Column('title', sa.String(length=255), nullable=False),
        sa.Column('file_extension', sa.String(length=20), nullable=False),
        sa.Column('file_size_bytes', sa.Integer(), nullable=False),
        sa.Column('file_path', sa.Text(), nullable=False),
        sa.Column('chunk_count', sa.Integer(), server_default='0', nullable=False),
        sa.Column('is_indexed', sa.Boolean(), server_default='false', nullable=False),
        sa.Column('uploaded_by_user_id', sa.String(), nullable=False),
        sa.Column('created_at', sa.DateTime(), nullable=False),
        sa.Column('updated_at', sa.DateTime(), nullable=False),
    )
    op.create_index('ix_documents_college_id', 'documents', ['college_id'])
    op.create_index('ix_documents_college_created', 'documents', ['college_id', 'created_at'])

    # 8. Document Chunks
    op.create_table(
        'document_chunks',
        sa.Column('id', sa.String(), nullable=False, primary_key=True),
        sa.Column('document_id', sa.String(), sa.ForeignKey('documents.id', ondelete='CASCADE'), nullable=False),
        sa.Column('college_id', sa.String(), sa.ForeignKey('colleges.id', ondelete='CASCADE'), nullable=False),
        sa.Column('chunk_index', sa.Integer(), nullable=False),
        sa.Column('content', sa.Text(), nullable=False),
        sa.Column('token_count', sa.Integer(), nullable=False),
        sa.Column('vector_id', sa.String(length=255), nullable=True),
        sa.Column('chunk_metadata', sa.JSON(), nullable=True),
        sa.Column('created_at', sa.DateTime(), nullable=False),
    )
    op.create_index('ix_document_chunks_document_id', 'document_chunks', ['document_id'])
    op.create_index('ix_document_chunks_college_id', 'document_chunks', ['college_id'])
    op.create_index('ix_document_chunks_vector_id', 'document_chunks', ['vector_id'])
    op.create_index('ix_document_chunks_college_doc', 'document_chunks', ['college_id', 'document_id'])

    # 9. Website Pages
    op.create_table(
        'website_pages',
        sa.Column('id', sa.String(), nullable=False, primary_key=True),
        sa.Column('college_id', sa.String(), sa.ForeignKey('colleges.id', ondelete='CASCADE'), nullable=False),
        sa.Column('url', sa.Text(), nullable=False),
        sa.Column('title', sa.String(length=255), nullable=True),
        sa.Column('crawled_content', sa.Text(), nullable=True),
        sa.Column('http_status', sa.Integer(), nullable=True),
        sa.Column('last_crawled_at', sa.DateTime(), nullable=True),
        sa.Column('created_at', sa.DateTime(), nullable=False),
    )
    op.create_index('ix_website_pages_college_id', 'website_pages', ['college_id'])

    # 10. Chat History
    op.create_table(
        'chat_history',
        sa.Column('id', sa.String(), nullable=False, primary_key=True),
        sa.Column('session_id', sa.String(length=255), nullable=False),
        sa.Column('student_id', sa.String(), sa.ForeignKey('students.id', ondelete='CASCADE'), nullable=False),
        sa.Column('college_id', sa.String(), sa.ForeignKey('colleges.id', ondelete='CASCADE'), nullable=False),
        sa.Column('role', sa.String(length=20), nullable=False),
        sa.Column('content', sa.Text(), nullable=False),
        sa.Column('citations', sa.JSON(), nullable=True),
        sa.Column('tokens_used', sa.Integer(), nullable=True),
        sa.Column('latency_ms', sa.Float(), nullable=True),
        sa.Column('created_at', sa.DateTime(), nullable=False),
    )
    op.create_index('ix_chat_history_session_id', 'chat_history', ['session_id'])
    op.create_index('ix_chat_history_student_id', 'chat_history', ['student_id'])
    op.create_index('ix_chat_history_college_id', 'chat_history', ['college_id'])
    op.create_index('ix_chat_college_student_session', 'chat_history', ['college_id', 'student_id', 'session_id'])

    # 11. Notifications
    op.create_table(
        'notifications',
        sa.Column('id', sa.String(), nullable=False, primary_key=True),
        sa.Column('college_id', sa.String(), sa.ForeignKey('colleges.id', ondelete='CASCADE'), nullable=False),
        sa.Column('user_id', sa.String(), nullable=False),
        sa.Column('title', sa.String(length=255), nullable=False),
        sa.Column('message', sa.Text(), nullable=False),
        sa.Column('is_read', sa.Boolean(), server_default='false', nullable=False),
        sa.Column('created_at', sa.DateTime(), nullable=False),
    )
    op.create_index('ix_notifications_college_id', 'notifications', ['college_id'])
    op.create_index('ix_notifications_user_id', 'notifications', ['user_id'])

    # 12. Connections
    op.create_table(
        'connections',
        sa.Column('id', sa.String(), nullable=False, primary_key=True),
        sa.Column('student_id', sa.String(), sa.ForeignKey('students.id', ondelete='CASCADE'), nullable=False),
        sa.Column('college_id', sa.String(), sa.ForeignKey('colleges.id', ondelete='CASCADE'), nullable=False),
        sa.Column('provider_type', sa.String(length=50), nullable=False),
        sa.Column('provider_account_id', sa.String(length=255), nullable=True),
        sa.Column('auth_credentials_encrypted', sa.Text(), nullable=True),
        sa.Column('is_connected', sa.Boolean(), server_default='true', nullable=False),
        sa.Column('last_synced_at', sa.DateTime(), nullable=True),
        sa.Column('created_at', sa.DateTime(), nullable=False),
        sa.UniqueConstraint('student_id', 'provider_type', name='uq_student_provider'),
    )
    op.create_index('ix_connections_student_id', 'connections', ['student_id'])
    op.create_index('ix_connections_college_id', 'connections', ['college_id'])

    # 13. API Keys
    op.create_table(
        'api_keys',
        sa.Column('id', sa.String(), nullable=False, primary_key=True),
        sa.Column('college_id', sa.String(), sa.ForeignKey('colleges.id', ondelete='CASCADE'), nullable=False),
        sa.Column('name', sa.String(length=100), nullable=False),
        sa.Column('key_hash', sa.String(length=255), nullable=False),
        sa.Column('is_active', sa.Boolean(), server_default='true', nullable=False),
        sa.Column('expires_at', sa.DateTime(), nullable=True),
        sa.Column('created_at', sa.DateTime(), nullable=False),
        sa.UniqueConstraint('key_hash'),
    )

    # 14. Connector Logs
    op.create_table(
        'connector_logs',
        sa.Column('id', sa.String(), nullable=False, primary_key=True),
        sa.Column('connector_id', sa.String(), nullable=False),
        sa.Column('college_id', sa.String(), sa.ForeignKey('colleges.id', ondelete='CASCADE'), nullable=False),
        sa.Column('status', sa.String(length=50), nullable=False),
        sa.Column('records_synced', sa.Integer(), server_default='0', nullable=False),
        sa.Column('error_message', sa.Text(), nullable=True),
        sa.Column('duration_ms', sa.Integer(), server_default='0', nullable=False),
        sa.Column('created_at', sa.DateTime(), nullable=False),
    )

    # 15. Crawl Jobs
    op.create_table(
        'crawl_jobs',
        sa.Column('id', sa.String(), nullable=False, primary_key=True),
        sa.Column('college_id', sa.String(), sa.ForeignKey('colleges.id', ondelete='CASCADE'), nullable=False),
        sa.Column('base_url', sa.Text(), nullable=False),
        sa.Column('status', sa.String(length=50), server_default='PENDING', nullable=False),
        sa.Column('pages_crawled', sa.Integer(), server_default='0', nullable=False),
        sa.Column('error_log', sa.Text(), nullable=True),
        sa.Column('created_at', sa.DateTime(), nullable=False),
        sa.Column('completed_at', sa.DateTime(), nullable=True),
    )

    # 16. Uploads
    op.create_table(
        'uploads',
        sa.Column('id', sa.String(), nullable=False, primary_key=True),
        sa.Column('college_id', sa.String(), sa.ForeignKey('colleges.id', ondelete='CASCADE'), nullable=False),
        sa.Column('original_filename', sa.String(length=255), nullable=False),
        sa.Column('stored_path', sa.Text(), nullable=False),
        sa.Column('file_size_bytes', sa.Integer(), nullable=False),
        sa.Column('uploaded_by_user_id', sa.String(), nullable=False),
        sa.Column('created_at', sa.DateTime(), nullable=False),
    )

    # 17. Settings
    op.create_table(
        'settings',
        sa.Column('id', sa.String(), nullable=False, primary_key=True),
        sa.Column('college_id', sa.String(), sa.ForeignKey('colleges.id', ondelete='CASCADE'), nullable=False),
        sa.Column('allowed_domains', sa.JSON(), nullable=True),
        sa.Column('custom_branding_logo_url', sa.Text(), nullable=True),
        sa.Column('primary_color_hex', sa.String(length=20), nullable=True),
        sa.Column('max_upload_size_mb', sa.Integer(), server_default='50', nullable=False),
        sa.Column('enable_erp_sync', sa.Boolean(), server_default='true', nullable=False),
        sa.Column('enable_lms_sync', sa.Boolean(), server_default='true', nullable=False),
        sa.Column('enable_library_sync', sa.Boolean(), server_default='true', nullable=False),
        sa.Column('vector_db_collection_name', sa.String(length=100), nullable=False),
        sa.Column('created_at', sa.DateTime(), nullable=False),
        sa.Column('updated_at', sa.DateTime(), nullable=False),
        sa.UniqueConstraint('college_id'),
    )

    # 18. Subscriptions
    op.create_table(
        'subscriptions',
        sa.Column('id', sa.String(), nullable=False, primary_key=True),
        sa.Column('college_id', sa.String(), sa.ForeignKey('colleges.id', ondelete='CASCADE'), nullable=False),
        sa.Column('tier', sa.String(length=50), nullable=False),
        sa.Column('status', sa.String(length=50), nullable=False),
        sa.Column('stripe_customer_id', sa.String(length=255), nullable=True),
        sa.Column('stripe_subscription_id', sa.String(length=255), nullable=True),
        sa.Column('current_period_end', sa.DateTime(), nullable=True),
        sa.Column('created_at', sa.DateTime(), nullable=False),
    )

    # 19. Audit Logs
    op.create_table(
        'audit_logs',
        sa.Column('id', sa.String(), nullable=False, primary_key=True),
        sa.Column('college_id', sa.String(), sa.ForeignKey('colleges.id', ondelete='CASCADE'), nullable=True),
        sa.Column('user_id', sa.String(), nullable=True),
        sa.Column('action', sa.String(length=100), nullable=False),
        sa.Column('resource_type', sa.String(length=100), nullable=False),
        sa.Column('resource_id', sa.String(), nullable=True),
        sa.Column('details', sa.JSON(), nullable=True),
        sa.Column('ip_address', sa.String(length=50), nullable=True),
        sa.Column('created_at', sa.DateTime(), nullable=False),
    )
    op.create_index('ix_audit_logs_college_id', 'audit_logs', ['college_id'])
    op.create_index('ix_audit_logs_user_id', 'audit_logs', ['user_id'])
    op.create_index('ix_audit_college_action', 'audit_logs', ['college_id', 'action'])

    # 20. Sessions
    op.create_table(
        'sessions',
        sa.Column('id', sa.String(), nullable=False, primary_key=True),
        sa.Column('user_id', sa.String(), nullable=False),
        sa.Column('token', sa.Text(), nullable=False),
        sa.Column('ip_address', sa.String(length=50), nullable=True),
        sa.Column('user_agent', sa.Text(), nullable=True),
        sa.Column('expires_at', sa.DateTime(), nullable=False),
        sa.Column('created_at', sa.DateTime(), nullable=False),
    )
    op.create_index('ix_sessions_user_id', 'sessions', ['user_id'])

    # 21. Refresh Tokens
    op.create_table(
        'refresh_tokens',
        sa.Column('id', sa.String(), nullable=False, primary_key=True),
        sa.Column('user_id', sa.String(), nullable=False),
        sa.Column('token_hash', sa.String(length=255), nullable=False),
        sa.Column('is_revoked', sa.Boolean(), server_default='false', nullable=False),
        sa.Column('expires_at', sa.DateTime(), nullable=False),
        sa.Column('created_at', sa.DateTime(), nullable=False),
        sa.UniqueConstraint('token_hash'),
    )
    op.create_index('ix_refresh_tokens_user_id', 'refresh_tokens', ['user_id'])
    op.create_index('ix_refresh_tokens_token_hash', 'refresh_tokens', ['token_hash'])


def downgrade() -> None:
    op.drop_table('refresh_tokens')
    op.drop_table('sessions')
    op.drop_table('audit_logs')
    op.drop_table('subscriptions')
    op.drop_table('settings')
    op.drop_table('uploads')
    op.drop_table('crawl_jobs')
    op.drop_table('connector_logs')
    op.drop_table('api_keys')
    op.drop_table('connections')
    op.drop_table('notifications')
    op.drop_table('chat_history')
    op.drop_table('website_pages')
    op.drop_table('document_chunks')
    op.drop_table('documents')
    op.drop_table('students')
    op.drop_table('admins')
    op.drop_table('role_permissions')
    op.drop_table('roles')
    op.drop_table('permissions')
    op.drop_table('colleges')
