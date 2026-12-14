from datetime import datetime, timedelta, timezone
from pathlib import Path


TITLE = "Welcome to MyTVDigital Live Events 24/7"
DESCRIPTION = f"{TITLE}."
CHANNEL_ID = "mytvdigital.live.events"


def main():
    today = datetime.now(timezone.utc).date()
    first_day = today - timedelta(days=1)
    programmes = []

    for day_offset in range(8):
        start = first_day + timedelta(days=day_offset)
        stop = start + timedelta(days=1)
        start_text = start.strftime("%Y%m%d000000 +0000")
        stop_text = stop.strftime("%Y%m%d000000 +0000")
        programmes.extend(
            [
                f'  <programme start="{start_text}" stop="{stop_text}" channel="{CHANNEL_ID}">',
                '    <title lang="en">{}</title>'.format(TITLE),
                f'    <desc lang="en">{DESCRIPTION}</desc>',
                "  </programme>",
            ]
        )

    content = "\n".join(
        [
            '<?xml version="1.0" encoding="UTF-8"?>',
            '<!DOCTYPE tv SYSTEM "http://xmltv.org/dtd/xmltv.dtd">',
            '<tv generator-info-name="MyTVDigital EPG">',
            f'  <channel id="{CHANNEL_ID}">',
            "    <display-name>MyTVDigital Live Events</display-name>",
            "  </channel>",
            *programmes,
            "</tv>",
            "",
        ]
    )
    feed_path = Path(__file__).resolve().parents[1] / "epg.xml"
    feed_path.write_text(content, encoding="utf-8")


if __name__ == "__main__":
    main()
