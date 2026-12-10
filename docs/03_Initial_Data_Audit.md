# CivicPulse – Initial Data Audit



## 1. Project Overview



**Project Name:** CivicPulse  

**Client:** Aravali Estates Facility Services (AEFS)



**Objective:** To inspect the raw CSV files and identify data-quality issues before data cleaning and analysis.



## 2. CSV Files Inspection



- Total CSV files: 12

- Total records: 31,722

- Reporting period: November 2025 to October 2026

- Columns in each monthly file: 11



### Monthly Record Count



| Month | Records |

|---|---:|

| November 2025 | 2,321 |

| December 2025 | 2,297 |

| January 2026 | 2,326 |

| February 2026 | 2,193 |

| March 2026 | 2,112 |

| April 2026 | 2,693 |

| May 2026 | 2,843 |

| June 2026 | 2,331 |

| July 2026 | 3,904 |

| August 2026 | 4,006 |

| September 2026 | 2,256 |

| October 2026 | 2,440 |

| **Total** | **31,722** |



## 3. Column Names



Each monthly CSV file contains the following 11 columns:



1. REQ_NO

2. RAISED_ON

3. COMPLETED_ON

4. CATEGORY

5. SITE

6. STATUS

7. SOURCE

8. RESIDENT

9. MOBILE

10. FLAT

11. PRIORITY



**Observation:** All 12 monthly files contain the same 11 column names.



## 4. Missing Values Analysis



| Column | Missing Values |

|---|---:|

| COMPLETED_ON | 3,760 |

| SITE | 1,294 |

| PRIORITY | 1,910 |



**Observations:**



- COMPLETED_ON: Some requests do not have completion timestamps.

- SITE: Some requests do not have site information. These should be classified as `Unallocated` according to the project requirements.

- PRIORITY: Some requests do not have priority information. A handling rule needs to be confirmed.



## 5. Category Values Analysis



We identified different category names and spelling variations.



| Category | Records |

|---|---:|

| PLUMBING | 5,285 |

| ELECTRICAL | 4,879 |

| AMENITY BOOKING | 2,902 |

| CARPENTRY | 2,882 |

| VISITOR PASS | 2,203 |

| SEEPAGE | 2,151 |

| INTERCOM | 1,865 |

| PEST CONTROL | 1,587 |

| LIFT | 1,035 |

| POWER FAILURE | 970 |

| PAINTING | 961 |

| Plumbing | 774 |

| Tap leak | 761 |

| PLUMBING - LEAKAGE | 731 |

| ELECTRICAL - NO POWER IN FLAT | 729 |

| Electrical | 710 |

| MCB tripping | 679 |

| LIFT NOT WORKING | 178 |

| Lift | 163 |

| Lift stuck | 148 |

| TEST | 129 |



**Observations:**



- Some categories have different spellings or letter cases.

- Some categories may represent similar service requests.

- Category standardization requires an approved mapping.

- TEST records must be excluded from service-request measures according to the project brief.



## 6. Status Values Analysis



| Status | Records |

|---|---:|

| COMPLETED | 25,742 |

| completed | 2,220 |

| ON HOLD | 1,392 |

| OPEN | 1,200 |

| open | 118 |

| ASSIGNED | 865 |

| assigned | 66 |

| on hold | 119 |



**Observations:**



- Status values appear in uppercase and lowercase.

- For example, `completed` and `COMPLETED` represent the same status.

- These values can be standardized to uppercase.



## 7. Key Issues Identified



1. Missing completion timestamps.

2. Missing site information.

3. Missing priority values.

4. Inconsistent category names.

5. Inconsistent status formats.

6. TEST records in the raw data.



## 8. Conclusion



The initial data audit was completed for all 12 monthly CSV files containing 31,722 records.



We inspected the file count, record count, column names, missing values, and category and status variations.



This helped us understand the raw data structure and identify issues that need to be addressed before data cleaning and processing.



**Current Status:** Initial data inspection completed. Final data cleaning, validation, analysis, dashboard development, and reporting are pending.



## 9. Next Steps



1. Complete duplicate-record investigation.

2. Investigate date and timestamp inconsistencies.

3. Identify records outside the reporting period.

4. Confirm category and priority mapping rules.

5. Prepare data-cleaning and validation rules.

