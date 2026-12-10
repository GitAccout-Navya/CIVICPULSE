# AEFS – Service Analytics Platform

## Project Overview

The objective is to analyse service request data from Aravali Estates Facility Services Private Limited (AEFS), monitor Service Level Agreement (SLA) performance, identify SLA breaches, calculate penalty exposure and generate business reports.

## Project Team

This project is collaboratively developed by a team of four members as part of a Data Science Internship.

## Project Objectives

- Analyse 12 months of service request data.
- Perform data cleaning and validation.
- Identify duplicate and missing records.
- Store structured data using DuckDB.
- Calculate SLA performance and penalty metrics.
- Develop an interactive dashboard.
- Generate weekly and monthly reports.

## Technology Stack

- Python 3.11+
- Pandas
- DuckDB
- SQL
- Streamlit
- Plotly
- Docker
- Git and GitHub

## Development Environment

- Python version: 3.11+
- Environment management: Python virtual environment
- Containerization: Docker
- Database: DuckDB
- Pipeline: One-command execution (to be implemented)

## Team Responsibilities

| No. | Role | Student Name | Confirmation |
|---|---|---|---|
| 1 | Loader | Sujal Anugade | Confirmed |
| 2 | Checks | Sujal Anugade | Confirmed |
| 3 | Warehouse | Bhavin Sapariya | Confirmed |
| 4 | Measures | Mangireddygari Navyasri | Confirmed |
| 5 | Dashboard | Boppa Shravan | Confirmed |
| 6 | Report | Boppa Shravan | Confirmed |

## Role Responsibilities

1. **Loader:** Import monthly CSV files and targets data.
2. **Checks:** Perform data quality checks and validation.
3. **Warehouse:** Create and manage DuckDB tables.
4. **Measures:** Calculate SLA performance, breaches and penalties.
5. **Dashboard:** Develop interactive dashboards.
6. **Report:** Prepare weekly and monthly business reports.

## Project Structure

The project will be organized into separate modules for data loading, data validation, database management, analytics, dashboard development and reporting.

## Project Status

Week 1 – Understand Brief and Set Up.

## Week 1 – Project Status

**Overall Status:** In Progress

### 1. Completed Activities

- Reviewed the Business Requirements Document (BRD) and project requirements.
- Reviewed the 12 monthly CSV files covering November 2025 to October 2026.
- Performed initial data-quality analysis on 31,722 records across 14 site contracts.
- Identified missing values, duplicate request numbers, inconsistent categories, status variations, and date-related issues.
- Identified 1,294 records with missing site information and 1,910 records with missing priority information.
- Identified 129 TEST records for further review.
- Prepared data-quality analysis scripts and supporting documentation.
- Created the initial project structure and setup files.
- Added the initial Python entry point (`main.py`) and Docker configuration (`Dockerfile`).
- Prepared the technical design document covering DuckDB tables and data-validation reason codes.
- Prepared client clarification questions based on the BRD and initial data analysis.

### 2. Key Technical Decisions

- Missing site information will be represented as `Unallocated` rather than automatically rejected.
- Invalid records will be tracked with specific rejection reason codes.
- SLA calculations will follow individual site contract rules.
- Site-specific SLA limits, penalty rates, and monthly penalty caps must be considered.
- Personal information such as resident names and mobile numbers must not appear in project outputs.

### 3. Pending Activities

- Obtain mentor/client clarification on the identified BRD questions.
- Get approval for the technical design document.
- Finalize DuckDB table structures and validation reason codes.
- Complete and test the initial data-loading pipeline.
- Verify the project setup and execution workflow with the team.

### 4. Week 1 Outcome

The initial project understanding, data investigation, technical planning, and repository setup activities have been carried out. The team is progressing towards implementing the data pipeline after resolving the outstanding requirements and obtaining the necessary approvals.
