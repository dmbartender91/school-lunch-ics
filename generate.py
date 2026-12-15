import os
from pathlib import Path
from my_school_menus import Client, DistrictId, MealType, SiteId, build_calendar

DISTRICT_ID = int(os.environ.get("DISTRICT_ID", "1000"))  # Replace with your District ID
SITE_ID = int(os.environ.get("SITE_ID", "2000"))          # Replace with your Site ID


def main() -> None:
    district_id = DistrictId(DISTRICT_ID)
    site_id = SiteId(SITE_ID)

    with Client() as client:
        site = client.site(district_id, site_id)
        menu = client.find_menu(district_id, site_id, MealType.LUNCH)
        days = client.days(district_id, menu)

        ics_bytes = build_calendar(site, menu, days).to_ical()

    out_dir = Path("public")
    out_dir.mkdir(exist_ok=True)
    (out_dir / "lunch.ics").write_bytes(ics_bytes)
    print(f"Generated {out_dir / 'lunch.ics'} ({len(ics_bytes)} bytes)")


if __name__ == "__main__":
    main()
