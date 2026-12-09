"""Join the fork's merge revision with upstream's 0164_player_count_unset

Production is at 0164_merge_user_videos (0163 + the fork's 0155_user_videos).
RomM 5.5.2 added 0164_player_count_unset off 0163, a second head. This
revision joins them; it changes nothing itself.

Revision ID: 0165_merge_fork_5_5_2
Revises: 0164_merge_user_videos, 0164_player_count_unset
Create Date: 2026-12-09 00:00:00.000000

"""

# revision identifiers, used by Alembic.
revision = "0165_merge_fork_5_5_2"
down_revision = ("0164_merge_user_videos", "0164_player_count_unset")
branch_labels = None
depends_on = None


def upgrade() -> None:
    pass


def downgrade() -> None:
    pass
