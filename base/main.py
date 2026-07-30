"""
Attention : INSTALLER TIKTOKLIVE
    pip install TikTokLive
"""

from TikTokLive import TikTokLiveClient
from TikTokLive.events import (
    ConnectEvent,
    DisconnectEvent,
    GiftEvent,
    FollowEvent,
    LikeEvent,
    CommentEvent
)

TIKTOK_USERNAME = "@TONUSERNAMETIKTOK"

client = TikTokLiveClient(unique_id=TIKTOK_USERNAME)


@client.on(ConnectEvent)
async def on_connect(event: ConnectEvent):
    print(f"✅ Connecté au live de {event.unique_id}")


@client.on(DisconnectEvent)
async def on_disconnect(event: DisconnectEvent):
    print("❌ Déconnecté du live")


@client.on(CommentEvent)
async def on_comment(event: CommentEvent):
    print({
        "type": "comment",
        "user": event.user.nickname,
        "comment": event.comment
    })


@client.on(FollowEvent)
async def on_follow(event: FollowEvent):
    print({
        "type": "follow",
        "user": event.user.nickname
    })


@client.on(LikeEvent)
async def on_like(event: LikeEvent):
    print({
        "type": "like",
        "user": event.user.nickname,
        "count": getattr(event, "count", 1)
    })


@client.on(GiftEvent)
async def on_gift(event: GiftEvent):
    if event.gift.streakable and event.streaking:
        return

    print({
        "type": "gift",
        "user": event.user.nickname,
        "gift": event.gift.name,
        "count": event.repeat_count,
        "diamond_count": event.gift.diamond_count
    })


if __name__ == "__main__":
    client.run()
