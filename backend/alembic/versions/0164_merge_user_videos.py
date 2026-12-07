"""Join the fork's videos migration with upstream's 0155-0163

0155_user_videos branched off 0154 before upstream added its own 0155, so the
fork has two heads. This revision joins them; it changes nothing itself.

Revision ID: 0164_merge_user_videos
Revises: 0163_roms_widen_search_indexes, 0155_user_videos
Create Date: 2026-12-07 00:00:00.000000

"""

# revision identifiers, used by Alembic.
revision = "0164_merge_user_videos"
down_revision = ("0163_roms_widen_search_indexes", "0155_user_videos")
branch_labels = None
depends_on = None


def upgrade() -> None:
    pass


def downgrade() -> None:
    pass
