from apscheduler.schedulers.background import (
    BackgroundScheduler
)

from datetime import datetime
import logging

from app.db.database import SessionLocal
from app.db.models import Post
from app.services.instagram import (
    post_to_instagram
)

# =====================================
# LOGGING
# =====================================
logging.basicConfig(level=logging.INFO)

logger = logging.getLogger(__name__)

# =====================================
# SCHEDULER INSTANCE
# =====================================
scheduler = BackgroundScheduler()


# =====================================
# CHECK & POST SCHEDULED POSTS
# =====================================
def check_scheduled_posts():
    """
    Check pending posts and publish
    them when scheduled time arrives.
    """

    db = SessionLocal()

    try:

        now = datetime.now()

        logger.info(
            "🔍 Checking scheduled posts..."
        )

        # Get pending posts
        posts = db.query(Post).filter(
            Post.status == "pending"
        ).all()

        if not posts:

            logger.info(
                "📭 No pending posts found"
            )

            return

        for post in posts:

            # Only post if time reached
            if (
                post.scheduled_time
                <= now
            ):

                logger.info(
                    f"🚀 Posting "
                    f"Post ID: {post.id}"
                )

                try:

                    # Instagram publish
                    result = (
                        post_to_instagram(
                            image_url=(
                                post.image_url
                            ),
                            caption=(
                                post.caption
                                or ""
                            )
                        )
                    )

                    # SUCCESS
                    if result.get(
                        "success"
                    ):

                        post.status = (
                            "posted"
                        )

                        logger.info(
                            f"✅ Successfully "
                            f"posted: "
                            f"{post.id}"
                        )

                    # FAILED
                    else:

                        post.status = (
                            "failed"
                        )

                        logger.error(
                            f"❌ Failed "
                            f"posting "
                            f"{post.id}"
                        )

                        logger.error(
                            f"Meta Error: "
                            f"{result.get('error')}"
                        )

                except Exception as post_error:

                    post.status = (
                        "failed"
                    )

                    logger.exception(
                        f"🔥 Error posting "
                        f"Post ID "
                        f"{post.id}: "
                        f"{str(post_error)}"
                    )

                # Save changes
                db.commit()

    except Exception as e:

        logger.exception(
            f"🔥 Scheduler DB Error: "
            f"{str(e)}"
        )

    finally:

        db.close()


# =====================================
# START SCHEDULER
# =====================================
def start_scheduler():
    """
    Start APScheduler safely.
    Prevent duplicate schedulers.
    """

    try:

        # Prevent duplicate scheduler
        if scheduler.running:

            logger.info(
                "⚠️ Scheduler already running"
            )

            return

        logger.info(
            "🚀 STARTING SCHEDULER..."
        )

        # =====================================
        # SCHEDULED POST CHECKER
        # =====================================
        scheduler.add_job(
            check_scheduled_posts,
            trigger="interval",
            seconds=10,
            id="scheduled_posts",
            replace_existing=True,
            max_instances=1
        )

        scheduler.start()

        logger.info(
            "✅ Scheduler running "
            "successfully"
        )

    except Exception as e:

        logger.exception(
            f"🔥 Scheduler Start Error: "
            f"{str(e)}"
        )