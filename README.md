# AEFS – Service Analytics Platform

## 1. Project Overview

The AEFS Service Analytics Platform is a collaborative data analytics project developed for Aravali Estates Facility Services Private Limited (AEFS) as part of a Data Science Internship.

The objective is to analyse service request data, monitor Service Level Agreement (SLA) performance, identify SLA breaches, calculate penalty exposure, and generate interactive dashboards and business reports.

The project covers 12 months of service request data, from November 2025 to October 2026, across 14 site contracts.

## 2. Project Team

The project is collaboratively developed by a team of four members, with responsibilities distributed across different development areas.

| No. | Role | Student Name | Confirmation |
|---|---|---|---|
| 1 | Loader | Sujal Anugade | Confirmed |
| 2 | Checks | Sujal Anugade | Confirmed |
| 3 | Warehouse | Bhavin Sapariya | Confirmed |
| 4 | Measures | Mangireddygari Navyasri | Confirmed |
| 5 | Dashboard | Boppa Shravan | Confirmed |
| 6 | Report | Boppa Shravan | Confirmed |

## 3. Project Objectives

- Analyse 12 months of service request data.
- Perform data cleaning and validation.
- Identify duplicate and missing records.
- Store structured data using DuckDB.
- Implement reliable data-loading and validation pipelines.
- Maintain rejected records with appropriate reason codes.
- Calculate SLA performance, breaches, and penalty metrics.
- Develop interactive dashboards.
- Generate weekly and monthly business reports.

## 4. Technology Stack

- Python 3.11+
- Pandas
- DuckDB
- SQL
- Streamlit
- Plotly
- Docker
- Git and GitHub

## 5. Development Environment

- Python version: 3.11+
- Environment management: Python virtual environment
- Containerization: Docker
- Database: DuckDB
- Data processing: Pandas
- Version control: Git and GitHub
- Pipeline execution: Python scripts

## 6. Team Responsibilities

1. **Loader – Sujal Anugade:** Import monthly CSV files and targets data.
2. **Checks – Sujal Anugade:** Perform data-quality checks and validation.
3. **Warehouse – Bhavin Sapariya:** Create and manage DuckDB tables.
4. **Measures – Mangireddygari Navyasri:** Calculate SLA performance, breaches, and penalties.
5. **Dashboard – Boppa Shravan:** Develop interactive dashboards.
6. **Report – Boppa Shravan:** Prepare weekly and monthly business reports.

---

# 7. Project Development Progress

## Week 1 – Understand Brief and Set Up

**Overall Status: Completed**

### 7.1 Activities Completed by the Team

- Reviewed the Business Requirements Document (BRD) and understood the project requirements.
- Examined all 12 monthly CSV files covering November 2025 to October 2026.
- Conducted an initial data-quality audit on 31,722 records across 14 site contracts.
- Identified duplicate request numbers, missing values, inconsistent categories, and status variations.
- Investigated missing site and priority information.
- Identified 1,910 records with missing priority information.
- Identified 129 TEST records for further investigation.
- Examined date-related inconsistencies and completion status variations.
- Prepared data-quality analysis scripts and supporting documentation.
- Established the initial project directory structure and development environment.
- Added the initial Python entry point (`main.py`) and Docker configuration (`Dockerfile`).
- Prepared technical design documentation covering DuckDB tables and validation reason codes.
- Documented clarification questions based on the BRD and initial data investigation.

### 7.2 Key Technical Decisions

- Missing site information will be represented as `Unallocated` rather than automatically rejected.
- Invalid records will be tracked using specific rejection reason codes.
- SLA calculations will follow individual site contract rules.
- Site-specific SLA limits, penalty rates, and monthly penalty caps will be considered.
- Personal information, including resident names and mobile numbers, will be excluded from project outputs.

### 7.3 Week 1 Outcome

The team completed the initial project understanding, data investigation, technical planning, documentation, and repository setup.

The groundwork was established for implementing the data processing pipeline.

---

## Week 2 – Data Loading and Rejection Handling

**Overall Status: Completed**

### 8.1 Activities Completed by the Team

- Set up the collaborative GitHub repository and Python virtual environment.
- Organized the project directories and supporting files.
- Implemented the rejects pipeline using Python, Pandas, and DuckDB.
- Developed validation logic to identify records that fail predefined checks.
- Created a rejects table to preserve invalid records separately.
- Implemented reason codes to identify why individual records were rejected.
- Captured source file information for rejected records.
- Established DuckDB tables for storing processed and rejected records.
- Implemented safe pipeline execution to rebuild pipeline outputs without retaining stale results.
- Executed the rejects pipeline successfully across all 12 monthly CSV files.
- Implemented monthly data-loading functionality.
- Maintained run log entries recording rows read, loaded, and set aside.
- Performed repeat-load testing to verify consistent row counts.
- Verified loading all twelve monthly files in different orders.
- Checked duplicate prevention during repeated and reordered loading.

### 8.2 Data Validation and Rejection Handling

The team implemented a rejection-handling mechanism to ensure that invalid records are not silently deleted or automatically corrected.

Rejected records are stored separately with their corresponding reason codes and source filenames.

The validation process includes checks for:

- Missing request numbers.
- Missing raised dates.
- Missing completion dates.
- Missing site information.
- Missing priority information.
- Other predefined validation failures.

**Implementation file:** `rejects_pipeline.py`

**Database:** DuckDB

**Objective:** Preserve source records, maintain data traceability, and make validation failures identifiable.

### 8.3 Monthly Data Processing

The team successfully processed all twelve monthly datasets:

| No. | Monthly File |
|---|---|
| 1 | November 2025 |
| 2 | December 2025 |
| 3 | January 2026 |
| 4 | February 2026 |
| 5 | March 2026 |
| 6 | April 2026 |
| 7 | May 2026 |
| 8 | June 2026 |
| 9 | July 2026 |
| 10 | August 2026 |
| 11 | September 2026 |
| 12 | October 2026 |

### 8.4 Week 2 – Team Tasks and Responsibilities

The team successfully completed the assigned data-loading and pipeline implementation tasks.

| Task | Assigned Member | Status |
|---|---|---|
| Load one monthly file end to end with a run log recording rows read, loaded, and set aside. | Sujal Anugade | Completed |
| Confirm that loading the same month twice leaves row counts unchanged using a repeat-load test. | Mangireddygari Navyasri | Completed |
| Load all twelve monthly files in any order without introducing duplicate rows. | Team | Completed |

### 8.5 Completed Data Pipeline Requirements

- **End-to-end monthly loading:** Successfully loaded monthly CSV files and maintained run log entries recording rows read, loaded, and set aside.
- **Repeat-load testing:** Verified that loading the same monthly file twice does not change the final row counts.
- **Twelve-month loading:** Successfully loaded all twelve monthly files in different orders.
- **Duplicate prevention:** Verified that duplicate records are not introduced during repeated or reordered loading.
- **Run logging:** Maintained execution records to track monthly file processing and loading results.
- **Rejection tracking:** Preserved rejected records with their corresponding reason codes and source filenames.

### 8.6 Week 2 Outcome

The team successfully completed the core data-loading and rejection-handling requirements.

All twelve monthly files can be processed, repeat loading has been tested, and duplicate prevention has been verified.

The pipeline maintains execution logs and preserves rejected records with reason codes and source file information.

---

# 9. Project Structure

The project is organized into separate modules for data loading, validation, database management, analytics, dashboard development, and reporting.

| File / Directory | Purpose |
|---|---|
| `main.py` | Initial project entry point |
| `Dockerfile` | Container configuration |
| `rejects_pipeline.py` | Data validation and rejection handling |
| `monthly_loader.py` | Monthly CSV loading implementation |
| `docs/design.md` | Technical design and database structure |
| `data/raw/` | Original monthly CSV files |
| `data/` | Project data directories |

## 10. Data Handling Principles

The team follows these principles throughout development:

- Preserve original source records.
- Store rejected records with reason codes and source filenames.
- Avoid silently deleting or correcting invalid records.
- Maintain data traceability.
- Ensure repeatable and reliable data-loading operations.
- Track processing through execution logs.
- Exclude resident personal information from dashboard and report outputs.
- Apply site-specific contract rules during SLA calculations.
- Prevent duplicate records during repeated data loading.

---

# 11. Overall Progress – Week 1 and Week 2

| Development Area | Status |
|---|---|
| BRD review and project understanding | Completed |
| Initial data-quality audit | Completed |
| Project structure and environment setup | Completed |
| Technical design documentation | Prepared |
| DuckDB setup | Completed |
| Rejects pipeline | Completed |
| Validation reason codes | Completed |
| End-to-end monthly loading | Completed |
| Run logging | Completed |
| Repeat-load testing | Completed |
| Twelve-month loading in any order | Completed |
| Duplicate prevention and verification | Completed |

---

# 12. Conclusion

During the first two weeks, the team established the project foundation, completed the initial data investigation, configured the development environment, and implemented the core data-loading and rejection-handling pipelines.

The team successfully completed the twelve-month loading requirement, repeat-load testing, duplicate prevention checks, and rejection tracking with appropriate reason codes and source file information.

These completed activities establish the foundation for the subsequent stages of the AEFS Service Analytics Platform.

All development activities documented in this README reflect collaborative team contributions, with responsibilities distributed among team members.

---

**Project:** AEFS – Service Analytics Platform  
**Organization:** Aravali Estates Facility Services Private Limited  
**Development:** Collaborative Data Science Internship Project  
**Repository:** [CIVICPULSE – GitHub](https://github.com/GitAccout-Navya/CIVICPULSE)
