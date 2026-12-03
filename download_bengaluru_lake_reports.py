#!/usr/bin/env python3
"""
Bulk downloader for Bengaluru Lake Monthly Water Quality Reports (July 2023 – November 2025).
Dataset published by Karnataka State Pollution Control Board (KSPCB) on OpenCity.in.
"""

import os
import sys
import time
import urllib.request
import urllib.error

REPORTS = [
    {
        "month": "2023-07",
        "title": "Lakes Water Quality Report July 2023",
        "filename": "2023-07_Bengaluru_Lake_Water_Quality_Report.pdf",
        "url": "https://data.opencity.in/dataset/cfc0632a-cfeb-4dff-b528-9f2bd69978e3/resource/fbc0e7d5-1021-49fc-85f0-c555c080d756/download/eeb2287e-ab49-4928-a2a1-4d0b4ed2ab2c.pdf",
    },
    {
        "month": "2023-08",
        "title": "Lakes Water Quality Report August 2023",
        "filename": "2023-08_Bengaluru_Lake_Water_Quality_Report.pdf",
        "url": "https://data.opencity.in/dataset/cfc0632a-cfeb-4dff-b528-9f2bd69978e3/resource/1be44ef3-c8a8-4586-85f3-47efe43aa1c5/download/296b2e95-496a-45a7-bcbf-1c4f5de0abcc.pdf",
    },
    {
        "month": "2023-09",
        "title": "Lakes Water Quality Report September 2023",
        "filename": "2023-09_Bengaluru_Lake_Water_Quality_Report.pdf",
        "url": "https://data.opencity.in/dataset/cfc0632a-cfeb-4dff-b528-9f2bd69978e3/resource/0930fe53-b967-4052-b651-a4da58866598/download/69068e64-3e95-4c95-ad6c-f869cb9ddde1.pdf",
    },
    {
        "month": "2023-10",
        "title": "Lakes Water Quality Report October 2023",
        "filename": "2023-10_Bengaluru_Lake_Water_Quality_Report.pdf",
        "url": "https://data.opencity.in/dataset/cfc0632a-cfeb-4dff-b528-9f2bd69978e3/resource/08243364-b0ff-4e8b-9a8b-e6f30e6334e1/download/f725397f-6466-43bd-853f-f645a0f89dc6.pdf",
    },
    {
        "month": "2023-12",
        "title": "Lakes Water Quality Report December 2023",
        "filename": "2023-12_Bengaluru_Lake_Water_Quality_Report.pdf",
        "url": "https://data.opencity.in/dataset/cfc0632a-cfeb-4dff-b528-9f2bd69978e3/resource/e456c215-dd22-4472-bee1-f917adfac5cb/download/c029f5ea-71a8-4495-ac86-85345696db2a.pdf",
    },
    {
        "month": "2024-01",
        "title": "Lakes Water Quality Report January 2024",
        "filename": "2024-01_Bengaluru_Lake_Water_Quality_Report.pdf",
        "url": "https://data.opencity.in/dataset/cfc0632a-cfeb-4dff-b528-9f2bd69978e3/resource/c5cf9074-82af-4c52-a989-2e0210f1e72b/download/98b0790e-8f68-46e6-9c20-f2da979f2fbc.pdf",
    },
    {
        "month": "2024-02",
        "title": "Lakes Water Quality Report February 2024",
        "filename": "2024-02_Bengaluru_Lake_Water_Quality_Report.pdf",
        "url": "https://data.opencity.in/dataset/cfc0632a-cfeb-4dff-b528-9f2bd69978e3/resource/1d380b65-ec39-4688-8a7d-d792a09a91be/download/4ce34d28-3057-4737-9295-9a18a2e33ed7.pdf",
    },
    {
        "month": "2024-03",
        "title": "Lakes Water Quality Report March 2024",
        "filename": "2024-03_Bengaluru_Lake_Water_Quality_Report.pdf",
        "url": "https://data.opencity.in/dataset/cfc0632a-cfeb-4dff-b528-9f2bd69978e3/resource/5dadb087-bc7b-4556-8469-97afbae8cb31/download/1d5fbdde-d593-4589-aca2-531b3a39f9b1.pdf",
    },
    {
        "month": "2024-04",
        "title": "Lakes Water Quality Report April 2024",
        "filename": "2024-04_Bengaluru_Lake_Water_Quality_Report.pdf",
        "url": "https://data.opencity.in/dataset/cfc0632a-cfeb-4dff-b528-9f2bd69978e3/resource/c92fbc08-65ad-40e4-8e94-5aeb7dd9bcc3/download/536d75ae-c5bf-43b2-8c49-023461c08972.pdf",
    },
    {
        "month": "2024-05",
        "title": "Lakes Water Quality Report May 2024",
        "filename": "2024-05_Bengaluru_Lake_Water_Quality_Report.pdf",
        "url": "https://data.opencity.in/dataset/cfc0632a-cfeb-4dff-b528-9f2bd69978e3/resource/95825c19-19a8-407f-bca3-3fd1a296f8b6/download/04037d30-7119-462e-89fb-fae189e1e8fe.pdf",
    },
    {
        "month": "2024-06",
        "title": "Lakes Water Quality Report June 2024",
        "filename": "2024-06_Bengaluru_Lake_Water_Quality_Report.pdf",
        "url": "https://data.opencity.in/dataset/cfc0632a-cfeb-4dff-b528-9f2bd69978e3/resource/0a78d27d-b652-41b9-8860-b12f8bcd7d6d/download/a0c02ed3-28a8-444d-9370-dff8e1be246b.pdf",
    },
    {
        "month": "2024-07",
        "title": "Lakes Water Quality Report July 2024",
        "filename": "2024-07_Bengaluru_Lake_Water_Quality_Report.pdf",
        "url": "https://data.opencity.in/dataset/cfc0632a-cfeb-4dff-b528-9f2bd69978e3/resource/e0f0aaf4-8315-4875-ae41-8651a4865ea7/download/4e3c1f9f-146b-4243-bf8a-9abed97731d9.pdf",
    },
    {
        "month": "2024-08",
        "title": "Lakes Water Quality Report August 2024",
        "filename": "2024-08_Bengaluru_Lake_Water_Quality_Report.pdf",
        "url": "https://data.opencity.in/dataset/cfc0632a-cfeb-4dff-b528-9f2bd69978e3/resource/3a0ecbfc-711f-47fb-a8e5-fe7cf574af4b/download/4e6cbd6e-40f9-47ac-91cb-08911a2ac0cc.pdf",
    },
    {
        "month": "2024-09",
        "title": "Lake Water Quality Report September 2024",
        "filename": "2024-09_Bengaluru_Lake_Water_Quality_Report.pdf",
        "url": "https://data.opencity.in/dataset/cfc0632a-cfeb-4dff-b528-9f2bd69978e3/resource/4c3015fc-cf3f-4490-b626-65c241387f78/download/67a93023-0eb3-44c5-abaa-7445f714dafd.pdf",
    },
    {
        "month": "2024-10",
        "title": "Lake Water Quality Report October 2024",
        "filename": "2024-10_Bengaluru_Lake_Water_Quality_Report.pdf",
        "url": "https://data.opencity.in/dataset/cfc0632a-cfeb-4dff-b528-9f2bd69978e3/resource/c9d70a11-e708-4cc1-bcfa-d7afdea3c4f9/download/02cb6a87-ac5e-4bd7-bba8-bf3398e991bb.pdf",
    },
    {
        "month": "2024-11",
        "title": "Lake Water Quality Report November 2024",
        "filename": "2024-11_Bengaluru_Lake_Water_Quality_Report.pdf",
        "url": "https://data.opencity.in/dataset/cfc0632a-cfeb-4dff-b528-9f2bd69978e3/resource/c4a3a304-3d71-40b7-ba13-d07ab495aff0/download/7b38c1b5-fd66-449c-b0da-91754f968b69.pdf",
    },
    {
        "month": "2024-12",
        "title": "Lake Water Quality Report December 2024",
        "filename": "2024-12_Bengaluru_Lake_Water_Quality_Report.pdf",
        "url": "https://data.opencity.in/dataset/cfc0632a-cfeb-4dff-b528-9f2bd69978e3/resource/60b2fb0c-2fa6-4495-8d69-409550683329/download/3a5c1998-6d94-48e1-a0ec-1c920c7517f1.pdf",
    },
    {
        "month": "2025-01",
        "title": "Lake Water Quality Report January 2025",
        "filename": "2025-01_Bengaluru_Lake_Water_Quality_Report.pdf",
        "url": "https://data.opencity.in/dataset/cfc0632a-cfeb-4dff-b528-9f2bd69978e3/resource/7d9de216-bed2-471b-8f6b-b299146006f6/download/539b6873-37a7-4479-abed-44999a923f4b.pdf",
    },
    {
        "month": "2025-02",
        "title": "Lake Water Quality Report February 2025",
        "filename": "2025-02_Bengaluru_Lake_Water_Quality_Report.pdf",
        "url": "https://data.opencity.in/dataset/cfc0632a-cfeb-4dff-b528-9f2bd69978e3/resource/25d0bedf-d3aa-4089-b87c-9bd95cdf662a/download/fa781621-ad55-45ee-bd71-02c7370fb25f.pdf",
    },
    {
        "month": "2025-03",
        "title": "Lake Water Quality Report March 2025",
        "filename": "2025-03_Bengaluru_Lake_Water_Quality_Report.pdf",
        "url": "https://data.opencity.in/dataset/cfc0632a-cfeb-4dff-b528-9f2bd69978e3/resource/a1565db8-2ecd-42b0-b197-86bce0640366/download/52d22032-4d61-4815-9ed5-876992757eed.pdf",
    },
    {
        "month": "2025-04",
        "title": "Lake Water Quality Report April 2025",
        "filename": "2025-04_Bengaluru_Lake_Water_Quality_Report.pdf",
        "url": "https://data.opencity.in/dataset/cfc0632a-cfeb-4dff-b528-9f2bd69978e3/resource/b8e4b804-d989-4737-b5f6-fc4d22916d12/download/7503e4a4-9735-4a23-a0db-a2de673aa70a.pdf",
    },
    {
        "month": "2025-05",
        "title": "Lake Water Quality Report May 2025",
        "filename": "2025-05_Bengaluru_Lake_Water_Quality_Report.pdf",
        "url": "https://data.opencity.in/dataset/cfc0632a-cfeb-4dff-b528-9f2bd69978e3/resource/58986f4c-1487-4192-929a-74a41ba21663/download/90991547-665b-4d79-8cce-68143b1de104.pdf",
    },
    {
        "month": "2025-06",
        "title": "Lake Water Quality Report June 2025",
        "filename": "2025-06_Bengaluru_Lake_Water_Quality_Report.pdf",
        "url": "https://data.opencity.in/dataset/cfc0632a-cfeb-4dff-b528-9f2bd69978e3/resource/4ea6f704-467f-4ce1-a071-b510f632bafd/download/june-2025.pdf",
    },
    {
        "month": "2025-07",
        "title": "Lake Water Quality Report July 2025",
        "filename": "2025-07_Bengaluru_Lake_Water_Quality_Report.pdf",
        "url": "https://data.opencity.in/dataset/cfc0632a-cfeb-4dff-b528-9f2bd69978e3/resource/60dd6a53-f247-43ea-9a4c-c4ee8c7b3b67/download/jul-2025.pdf",
    },
    {
        "month": "2025-08",
        "title": "Lake Water Quality Report August 2025",
        "filename": "2025-08_Bengaluru_Lake_Water_Quality_Report.pdf",
        "url": "https://data.opencity.in/dataset/cfc0632a-cfeb-4dff-b528-9f2bd69978e3/resource/1524e95e-2a5d-4992-b798-5510c0ceda39/download/aug_2025.pdf",
    },
    {
        "month": "2025-09",
        "title": "Lake Water Quality Report September 2025",
        "filename": "2025-09_Bengaluru_Lake_Water_Quality_Report.pdf",
        "url": "https://data.opencity.in/dataset/cfc0632a-cfeb-4dff-b528-9f2bd69978e3/resource/2c87eaca-1cdf-4233-b966-0dc8102cbdbf/download/sept_2025.pdf",
    },
    {
        "month": "2025-10",
        "title": "Lake Water Quality Report October 2025",
        "filename": "2025-10_Bengaluru_Lake_Water_Quality_Report.pdf",
        "url": "https://data.opencity.in/dataset/cfc0632a-cfeb-4dff-b528-9f2bd69978e3/resource/3c59e762-ad6f-4bcf-aa2a-08806a312efa/download/water-quality-data-of-bengaluru-lakes-for-the-month-of-october-2025.pdf",
    },
    {
        "month": "2025-11",
        "title": "Lake Water Quality Report November 2025",
        "filename": "2025-11_Bengaluru_Lake_Water_Quality_Report.pdf",
        "url": "https://data.opencity.in/dataset/cfc0632a-cfeb-4dff-b528-9f2bd69978e3/resource/04e56a1e-8931-4005-8887-d42dc329673f/download/water-quality-nov-25.pdf",
    },
]

HEADERS = {
    "User-Agent": (
        "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
        "AppleWebKit/537.36 (KHTML, like Gecko) "
        "Chrome/120.0.0.0 Safari/537.36"
    )
}


def download_reports(output_dir="bengaluru_lake_reports", max_retries=3, delay_between=1.0):
    os.makedirs(output_dir, exist_ok=True)
    total = len(REPORTS)
    print(f"============================================================")
    print(f" Starting download of {total} Bengaluru Lake Water Quality Reports")
    print(f" Target folder: {os.path.abspath(output_dir)}")
    print(f"============================================================\n")

    successful = 0
    failed = []

    for i, item in enumerate(REPORTS, start=1):
        target_path = os.path.join(output_dir, item["filename"])
        print(f"[{i:02d}/{total:02d}] Downloading: {item['filename']} ... ", end="", flush=True)

        if os.path.exists(target_path) and os.path.getsize(target_path) > 0:
            print("SKIPPED (already exists)")
            successful += 1
            continue

        req = urllib.request.Request(item["url"], headers=HEADERS)
        downloaded = False

        for attempt in range(1, max_retries + 1):
            try:
                with urllib.request.urlopen(req, timeout=30) as response, open(target_path, "wb") as out_file:
                    data = response.read()
                    out_file.write(data)
                size_kb = len(data) / 1024
                print(f"OK ({size_kb:.1f} KB)")
                downloaded = True
                successful += 1
                break
            except Exception as e:
                if attempt < max_retries:
                    time.sleep(2)
                else:
                    print(f"FAILED ({e})")
                    failed.append((item["filename"], str(e)))

        if delay_between > 0:
            time.sleep(delay_between)

    print("\n============================================================")
    print(f"Download Summary: {successful}/{total} files saved successfully.")
    if failed:
        print(f"Failed files ({len(failed)}):")
        for name, err in failed:
            print(f" - {name}: {err}")
    print("============================================================")


if __name__ == "__main__":
    dest_dir = sys.argv[1] if len(sys.argv) > 1 else "bengaluru_lake_reports"
    download_reports(output_dir=dest_dir)