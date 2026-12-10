# CivicPulse Technical Design



## Tables



* **Raw tables:** Store the original records imported from the monthly CSV files.
* **Rejects table:** Store records that fail validation and require investigation or correction.
* **Run log table:** Track each data pipeline execution, including its start time, end time and execution status.
* **Fact table:** Store validated request-level data used for business analysis and penalty calculations.
* **Dimension tables:** Store descriptive information such as site, category, priority, status and date.
* **Daily tables:** Store daily aggregated results required for reporting and dashboard analysis.





### 1. Raw Requests Table



**Purpose:** Preserve all original request records imported from the monthly CSV files without modifying the source values.



**Proposed columns:**



* record_id
* REQ_NO
* RAISED_ON
* COMPLETED_ON
* CATEGORY
* SITE
* STATUS
* SOURCE
* RESIDENT
* MOBILE
* FLAT
* PRIORITY
* source_file
* loaded_at



**Design rule:** Each imported source row must have a unique internal record_id. The original REQ_NO must be preserved because duplicate request numbers exist.





### 2. Rejects Table



**Purpose:** Store records that fail validation or require investigation, while preserving the original records in the raw table.



**Proposed columns:**



* reject_id
* record_id
* REQ_NO
* reason_code
* reason_description
* source_file
* detected_at



**Design rule:** A rejected record must remain traceable to its original raw record. Multiple issues may be recorded for the same record.





### 3. Run Log Table



**Purpose:** Track every execution of the CivicPulse data pipeline and maintain its execution history.



**Proposed columns:**



* run_id
* started_at
* completed_at
* run_status
* total_records
* accepted_records
* rejected_records
* error_message



**Design rule:** Each pipeline execution must have a unique run_id. The run status and record counts must be recorded to support monitoring and troubleshooting.





### 4. Fact Requests Table



**Purpose:** Store validated request-level information required for business analysis, response-time calculations and penalty exposure reporting.



**Proposed columns:**



* record_id
* REQ_NO
* raised_date_key
* completed_date_key
* site_key
* category_key
* priority_key
* status_key
* SOURCE
* RAISED_ON
* COMPLETED_ON
* response_hours
* penalty_amount





**Design rule:** Each fact record must be traceable to its original raw record using record_id. Dimension keys connect each request to its corresponding site, category, priority, status and date information. Response hours and penalty amounts must be calculated using approved contract rules.





### 5. Dimension Tables



**Purpose:** Store descriptive information that supports filtering, grouping and analyzing service-request records.



**Proposed dimension tables:**



1. **dim_site**
* site_key
* site_name



2. **dim_category**
* category_key
* category_name



3. **dim_priority**
* priority_key
* priority_name



4. **dim_status**
* status_key
* status_name



5. **dim_date**
* date_key
* full_date
* day
* month
* quarter
* year



**Design rule:** Each dimension table must have a unique key. The Fact table will use these keys to connect request records with descriptive information.







### 5.1 Site Contract Targets Table



**Purpose:** Store site-specific contractual SLA and penalty information required for response-time evaluation and penalty calculations.



**Proposed table: site_contract_targets**



* SITE
* P1_HRS
* P2_HRS
* P3_HRS
* HOURS_BASIS
* P1_RATE
* P2_RATE
* P3_RATE
* MONTHLY_CAP_RS



**Design rule:** Contract target values must be linked to the corresponding site. SLA hours, penalty rates and monthly caps must be applied according to approved contract rules. Any unclear or missing contract information must be confirmed before calculating penalties.





### 6. Daily Summary Tables



**Purpose:** Store daily aggregated request information to support reporting, monitoring and dashboard analysis.



**Proposed table: daily_site_summary**



* date_key
* site_key
* total_requests
* completed_requests
* open_requests
* on_hold_requests
* total_penalty_amount



**Design rule:** Each summary record represents one site for one reporting date. The site_key connects the summary record to the dim_site table. Aggregated values must be calculated from validated request-level data using approved reporting rules.



## 7. Row-Check Reason Codes



**Purpose:** Define standardized reason codes to identify and track data-quality issues detected during the CivicPulse validation process.



| Reason Code | Description |

|---|---|

| MISSING_REQ_NO | Request number is missing. |

| MISSING_RAISED_ON | Request raised timestamp is missing. |

| MISSING_COMPLETED_ON | Completion timestamp is missing. |

| MISSING_SITE | Site information is missing. |

| MISSING_PRIORITY | Request priority is missing. |

| INVALID_RAISED_ON | Raised timestamp cannot be parsed. |

| INVALID_COMPLETED_ON | Completion timestamp cannot be parsed. |

| COMPLETION_BEFORE_RAISED | Completion timestamp is earlier than raised timestamp. |

| DUPLICATE_REQUEST | Request number appears in multiple records. |

| TEST_RECORD | Record is identified as a test record. |

| UNKNOWN_PRIORITY | Priority is not covered by approved priority rules. |

| UNKNOWN_STATUS | Request status is not recognized. |

| CATEGORY_MAPPING_REQUIRED | Category needs an approved standard mapping. |

| SOURCE_MONTH_MISMATCH | Raised month differs from the source filename month. |

| OUTSIDE_REPORTING_PERIOD | Request date falls outside the reporting period. |



**Design rule:** Every validation issue must have a standardized reason code and a clear description. Original records must remain traceable, and records requiring clarification must not be automatically deleted.

