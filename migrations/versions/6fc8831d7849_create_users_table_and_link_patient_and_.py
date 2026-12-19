
"""Create users table and link patient and doctor profiles

Revision ID: 6fc8831d7849
Revises: aba17ab90cb0
Create Date: 2026-12-17 03:13:47.840942

"""

from alembic import op
import sqlalchemy as sa


# Revision identifiers used by Alembic.
revision = '6fc8831d7849'
down_revision = 'aba17ab90cb0'
branch_labels = None
depends_on = None


def upgrade():

    op.create_table(
        'users',
        sa.Column('id', sa.Integer(), nullable=False),
        sa.Column('email', sa.String(length=150), nullable=False),
        sa.Column('password_hash', sa.String(length=255), nullable=False),
        sa.Column('role', sa.Enum('patient', 'doctor', 'admin'), nullable=False),
        sa.Column('created_at', sa.DateTime(), nullable=False),
        sa.PrimaryKeyConstraint('id'),
        sa.UniqueConstraint('email', name='uq_users_email')
    )

    with op.batch_alter_table('doctors', schema=None) as batch_op:

        batch_op.add_column(
            sa.Column('user_id', sa.Integer(), nullable=True)
        )

        batch_op.create_unique_constraint(
            'uq_doctors_user_id',
            ['user_id']
        )

        batch_op.create_foreign_key(
            'fk_doctors_user_id',
            'users',
            ['user_id'],
            ['id']
        )

    with op.batch_alter_table('patients', schema=None) as batch_op:

        batch_op.add_column(
            sa.Column('user_id', sa.Integer(), nullable=True)
        )

        batch_op.create_unique_constraint(
            'uq_patients_user_id',
            ['user_id']
        )

        batch_op.create_foreign_key(
            'fk_patients_user_id',
            'users',
            ['user_id'],
            ['id']
        )


def downgrade():

    with op.batch_alter_table('patients', schema=None) as batch_op:

        batch_op.drop_constraint(
            'fk_patients_user_id',
            type_='foreignkey'
        )

        batch_op.drop_constraint(
            'uq_patients_user_id',
            type_='unique'
        )

        batch_op.drop_column('user_id')

    with op.batch_alter_table('doctors', schema=None) as batch_op:

        batch_op.drop_constraint(
            'fk_doctors_user_id',
            type_='foreignkey'
        )

        batch_op.drop_constraint(
            'uq_doctors_user_id',
            type_='unique'
        )

        batch_op.drop_column('user_id')

    op.drop_table('users')
