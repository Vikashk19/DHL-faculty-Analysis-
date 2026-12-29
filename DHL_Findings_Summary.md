# DHL U.S. Facility Network — Findings Summary

Computed directly from `DHL_Facilities data.csv` (**24,072 facilities × 18 columns**; 0 null cells).

## Key Network Highlights
- **Total Facilities:** `24,072` across **51** states/DC and **3,655** cities.
- **Geocoding Quality (`MATCH_STATUS`):** `OK` = **22,526** (93.6%), `Zip Centroid` = **1,469** (6.1%).
- **Saturday Pickup Coverage:** `3,020` facilities offer Saturday pickup (**12.5%**); `21,052` do not (**87.5%**).
- **Data Quality Finding:** `ADDRESS2` is `"NOT AVAILABLE"` in 99.98% of rows (`24,066 / 24,072`), and `PLACEMENT` is `"Not Available"` in 93.9% (`22,594 / 24,072`). `LAST_PICKUP` holds schedule strings (e.g., `"6:00 Pm [M-F]"`), not calendar timestamps.

## Location Types
| Location Type | Count | Share |
|---|---:|---:|
| Drop Box | 19,776 | 82.2% |
| DHL Authorized Shipping Center | 3,885 | 16.1% |
| DHL Staffed Facility | 326 | 1.4% |
| Drop Off Facility | 85 | 0.4% |

## Top 10 States
| State | Facilities | Share |
|---|---:|---:|
| TX | 2,223 | 9.2% |
| FL | 2,101 | 8.7% |
| CA | 2,004 | 8.3% |
| IL | 1,336 | 5.6% |
| OH | 1,260 | 5.2% |
| PA | 1,077 | 4.5% |
| NJ | 1,075 | 4.5% |
| NY | 1,072 | 4.5% |
| GA | 986 | 4.1% |
| MI | 879 | 3.7% |

## Top Weekday Pickup Cutoffs
| Cutoff Time | Facilities |
|---|---:|
| 6:00 PM | 6,362 |
| 5:00 PM | 3,240 |
| 5:30 PM | 2,815 |
| 6:30 PM | 2,068 |
| 4:00 PM | 1,798 |
| 7:00 PM | 1,616 |
