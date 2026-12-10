# CivicPulse – Data Quality Report



## 1. Introduction



This document presents the detailed data-quality findings from the initial investigation of the CivicPulse dataset provided by Aravali Estates Facility Services (AEFS).



The purpose is to identify missing values, duplicate records, inconsistent categories, TEST records, and date-related issues before implementing the final data-processing pipeline.



## 2. Dataset Summary



| Description | Result |

|---|---:|

| Total CSV files | 12 |

| Total records | 31,722 |

| Monthly reporting period | Nov 2025 – Oct 2026 |

| Unique request numbers | 30,630 |

| Duplicate request groups | 1,088 |



## 3. Missing Values Analysis



The following missing values were identified:



| Column | Missing Values |

|---|---:|

| COMPLETED_ON | 3,760 |

| SITE | 1,294 |

| PRIORITY | 1,910 |



### Findings



- Missing completion timestamps may represent requests that are still open or unfinished.

- Missing site values should be classified as `Unallocated`, according to the project requirements.

- Missing priority values require an approved handling rule.



## 4. Duplicate Records Analysis



The duplicate investigation identified:



| Description | Count |

|---|---:|

| Total records | 31,722 |

| Unique request numbers | 30,630 |

| Duplicate request groups | 1,088 |

| Extra rows in duplicate groups | 1,092 |

| Cross-source duplicate groups | 639 |

| Same-source duplicate groups | 449 |

| Groups containing more than 2 rows | 4 |



### Duplicate Comparison Findings



We compared records sharing the same request number.



- 959 duplicate groups had matching business details.

- 129 duplicate groups had differences.

- All 129 conflicting groups had differences only in the CATEGORY column.

- 637 matching groups appeared across multiple sources.

- 2 conflicting groups appeared across multiple sources.



### Findings



Duplicate request numbers may occur because the same request is recorded through different channels.



Therefore, duplicate request numbers should not automatically be deleted. A suitable deduplication rule needs to be established.



## 5. TEST Records Analysis



A total of 129 records were identified with the category `TEST`.



The investigation found:



| Description | Count |

|---|---:|

| Total TEST records | 129 |

| Request groups containing TEST | 129 |

| TEST groups with non-TEST counterparts | 129 |

| TEST-only groups | 0 |

| Groups with exactly 1 TEST and 1 non-TEST row | 125 |

| Groups with multiple TEST or non-TEST rows | 4 |



### Findings



- Every TEST record had a non-TEST counterpart with the same request number.

- The 129 conflicting duplicate groups differed only in CATEGORY.

- TEST records should be excluded from service-request measures according to the project brief.

- The corresponding non-TEST records should be retained for further processing.



TEST records should be kept in the audit trail with an appropriate exclusion reason.



## 6. Date and Timestamp Analysis



The RAISED_ON and COMPLETED_ON columns contain multiple date formats.



Examples identified:



- ISO format: `2026-06-02T09:07:00`

- Day-month-year format: `10-06-2026 06:22`

- Day/month/year format: `15/06/26 10:18 AM`



### Timestamp Findings



| Description | Count |

|---|---:|

| Invalid RAISED_ON timestamps | 0 |

| Invalid nonblank COMPLETED_ON timestamps | 0 |

| Completion timestamps earlier than raised timestamps | 421 |

| Records where raised month differs from filename month | 1,196 |



### Findings



- Multiple date formats need consistent parsing.

- 421 records have completion timestamps earlier than their raised timestamps.

- 1,196 records have a raised month different from the month indicated by their source filename.



These records require further investigation before SLA calculations.



## 7. Reporting Period Analysis



The reporting period is November 2025 to October 2026.



The raised-date investigation identified:



| Description | Records |

|---|---:|

| Records within reporting period | 31,377 |

| Records before reporting period | 164 |

| Records after reporting period | 181 |

| Total records outside reporting period | 345 |



### Findings



- 345 records fall outside the required reporting period.

- 851 additional in-scope records have a raised month different from their source filename month.

- The actual request month should be determined using RAISED_ON, according to the project brief.

- Client clarification is required regarding how out-of-period records should be handled in Release 1.0.



## 8. Category and Status Inconsistencies



### Category Issues



Different naming formats and spelling variations were found in the CATEGORY column.



Examples:



- PLUMBING and Plumbing

- ELECTRICAL and Electrical

- LIFT and Lift

- Tap leak and PLUMBING - LEAKAGE



These categories need an approved standardization mapping before final analysis.



### Status Issues



The STATUS column contains uppercase and lowercase variations.



Examples:



- COMPLETED and completed

- OPEN and open

- ASSIGNED and assigned

- ON HOLD and on hold



These values can be standardized to uppercase.



## 9. Other Data-Quality Observations



### Priority Values



The PRIORITY column contains:



- P1: 4,523

- P2: 9,479

- P3: 10,719

- Urgent: 3,217

- High: 1,874

- Missing: 1,910



The target rules define P1, P2, and P3. Mapping Urgent and High to these priority levels requires client approval.



### June 2026 File



The project brief mentioned a different structure for the June 2026 file. However, the header inspection found the same 11 columns as the other monthly files.



Further structural investigation may be required.



## 10. Recommended Actions



1. Standardize date formats.

2. Investigate the 421 completion-before-raised timestamps.

3. Confirm how to handle the 345 out-of-period records.

4. Establish a duplicate-handling rule.

5. Exclude TEST records from service-request measures while retaining an audit trail.

6. Confirm category standardization rules.

7. Confirm Urgent and High priority mappings.

8. Normalize status values to uppercase.

9. Classify missing site values as Unallocated.

10. Confirm how missing priority values should be handled.



## 11. Conclusion



The detailed investigation identified several data-quality issues that must be considered before building the final CivicPulse data pipeline.



The main findings include 1,088 duplicate request groups, 129 TEST records, 421 completion-before-raised timestamps, 1,196 filename and raised-month mismatches, and 345 records outside the reporting period.



These findings will help the team define appropriate data-cleaning, validation, and processing rules.



**Current Status:** Data-quality investigation completed for the checks documented above. Final cleaning rules and client-dependent decisions are still pending.

