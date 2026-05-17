import requests
from typing import Dict, Any

from app.config import config


class InstagramAPI:
    """
    Instagram API Service

    Handles:
    1. Instagram DMs
    2. Instagram posting
    """

    def __init__(self):

        # =================================
        # TOKENS
        # =================================
        self.dm_access_token = (
            config.INSTAGRAM_ACCESS_TOKEN
        )

        # fallback to DM token
        self.page_access_token = (
            config.PAGE_ACCESS_TOKEN
            or config.INSTAGRAM_ACCESS_TOKEN
        )

        self.business_account_id = (
            config.INSTAGRAM_BUSINESS_ACCOUNT_ID
        )

        # =================================
        # BASE URLS
        # =================================
        self.dm_base_url = (
            "https://graph.instagram.com/v25.0"
        )

        self.post_base_url = (
            "https://graph.facebook.com/v25.0"
        )

        # =================================
        # DEBUG CONFIG VALUES
        # =================================
        print("\n🔥 INSTAGRAM API INIT")

        print(
            "BUSINESS ACCOUNT:",
            self.business_account_id
        )

        print(
            "DM TOKEN EXISTS:",
            bool(self.dm_access_token)
        )

        print(
            "PAGE TOKEN EXISTS:",
            bool(self.page_access_token)
        )

        if self.dm_access_token:
            print(
                "DM TOKEN:",
                self.dm_access_token[:25],
                "..."
            )

        if self.page_access_token:
            print(
                "PAGE TOKEN:",
                self.page_access_token[:25],
                "..."
            )

    # ==========================================
    # SEND INSTAGRAM MESSAGE
    # ==========================================
    def send_message(
        self,
        recipient_id: str,
        message_text: str
    ) -> Dict[str, Any]:

        url = (
            f"{self.dm_base_url}/"
            f"{self.business_account_id}"
            f"/messages"
        )

        headers = {
            "Authorization":
                f"Bearer "
                f"{self.dm_access_token}",
            "Content-Type":
                "application/json"
        }

        payload = {
            "recipient": {
                "id": recipient_id
            },
            "message": {
                "text": message_text
            }
        }

        try:

            print("\n📩 SENDING DM")

            print("URL:", url)

            print(
                "RECIPIENT:",
                recipient_id
            )

            print(
                "MESSAGE:",
                message_text
            )

            response = requests.post(
                url,
                headers=headers,
                json=payload,
                timeout=30
            )

            print(
                "STATUS CODE:",
                response.status_code
            )

            print(
                "RAW RESPONSE:",
                response.text
            )

            data = response.json()

            if response.status_code >= 400:

                print(
                    "❌ META API ERROR:",
                    data
                )

                return {
                    "success": False,
                    "error": data
                }

            print(
                "✅ MESSAGE SENT"
            )

            return {
                "success": True,
                "data": data
            }

        except requests.exceptions.RequestException as e:

            print(
                "❌ REQUEST ERROR:"
            )

            print(str(e))

            return {
                "success": False,
                "error": str(e)
            }

        except Exception as e:

            print(
                "❌ UNKNOWN ERROR:"
            )

            print(str(e))

            return {
                "success": False,
                "error": str(e)
            }

    # ==========================================
    # POST TO INSTAGRAM
    # ==========================================
    def post_to_instagram(
        self,
        image_url: str,
        caption: str = ""
    ) -> Dict[str, Any]:

        try:

            print(
                "\n🚀 CREATING MEDIA"
            )

            # STEP 1
            # Create media container
            create_url = (
                f"{self.post_base_url}/"
                f"{self.business_account_id}"
                f"/media"
            )

            create_payload = {
                "image_url":
                    image_url,
                "caption":
                    caption,
                "access_token":
                    self.page_access_token
            }

            print(
                "CREATE URL:",
                create_url
            )

            create_response = requests.post(
                create_url,
                data=create_payload,
                timeout=30
            )

            print(
                "CREATE RESPONSE:"
            )

            print(
                create_response.text
            )

            create_response.raise_for_status()

            creation_id = (
                create_response
                .json()
                .get("id")
            )

            if not creation_id:

                return {
                    "success": False,
                    "error":
                        "No creation_id received"
                }

            print(
                "✅ CREATION ID:",
                creation_id
            )

            # STEP 2
            # Publish media
            publish_url = (
                f"{self.post_base_url}/"
                f"{self.business_account_id}"
                f"/media_publish"
            )

            publish_payload = {
                "creation_id":
                    creation_id,
                "access_token":
                    self.page_access_token
            }

            publish_response = requests.post(
                publish_url,
                data=publish_payload,
                timeout=30
            )

            print(
                "PUBLISH RESPONSE:"
            )

            print(
                publish_response.text
            )

            publish_response.raise_for_status()

            print(
                "✅ POST PUBLISHED"
            )

            return {
                "success": True,
                "data":
                    publish_response.json()
            }

        except requests.exceptions.RequestException as e:

            error_text = (
                e.response.text
                if e.response
                else str(e)
            )

            print(
                "❌ POST ERROR:"
            )

            print(error_text)

            return {
                "success": False,
                "error": error_text
            }

        except Exception as e:

            print(
                "❌ UNKNOWN ERROR:"
            )

            print(str(e))

            return {
                "success": False,
                "error": str(e)
            }


# ==========================================
# SINGLETON INSTANCE
# ==========================================
instagram_api = InstagramAPI()


# ==========================================
# WRAPPER FUNCTIONS
# ==========================================
def send_message(
    recipient_id: str,
    message_text: str
):
    return instagram_api.send_message(
        recipient_id,
        message_text
    )


def post_to_instagram(
    image_url: str,
    caption: str = ""
):
    return instagram_api.post_to_instagram(
        image_url,
        caption
    )


# ==========================================
# EXPORTS
# ==========================================
__all__ = [
    "instagram_api",
    "send_message",
    "post_to_instagram",
    "InstagramAPI"
]