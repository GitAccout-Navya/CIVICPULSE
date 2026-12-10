# CivicPulse – Project Overview



## 1. Project Introduction



**Project Name:** CivicPulse  

**Client:** Aravali Estates Facility Services Private Limited (AEFS)  

**Project Release:** Release 1.0  

**Project Domain:** Data Science and Analytics



CivicPulse is a data analytics project that focuses on analyzing service requests received from different residential societies managed by AEFS.



The project uses monthly CSV data to understand service request patterns, monitor service performance, identify delays, and analyze penalty exposure across different sites.



## 2. Client Problem Statement



The client wants to understand how service requests are handled across different residential sites.



The main business question is:



**Which sites and service categories account for the highest penalty exposure, and how much of that exposure comes from requests placed on hold?**



The project aims to organize the available data and present useful insights through a dashboard and reports.



## 3. Project Objectives



The main objectives are:



1. Analyze monthly service request data.

2. Identify service request patterns across different sites.

3. Monitor weekly request positions by site.

4. Prepare monthly site performance statements.

5. Identify SLA breaches and penalty exposure.

6. Analyze requests that are placed on hold.

7. Present important findings through an interactive dashboard.

8. Prepare a final findings report for the client.



## 4. Project Data



The project provides 12 monthly CSV files covering November 2025 to October 2026.



- Total CSV files: 12

- Total records: 31,722

- Number of sites: 14

- Data format: CSV



The monthly files contain information such as:



- Request number

- Request raised date

- Request completion date

- Service category

- Site name

- Request status

- Request source

- Resident information

- Flat information

- Priority



A separate targets file contains site-specific SLA and penalty rules.



## 5. Project Scope



The Release 1.0 scope includes:



- Weekly request position by site.

- Monthly site statements.

- SLA performance analysis.

- Penalty exposure calculations.

- Analysis of requests on hold.

- Interactive dashboard.

- Final findings report.



## 6. Project Exclusions



The following items are outside the Release 1.0 service request measures:



- Amenity bookings.

- Visitor passes.

- TEST records.

- Forecasting.

- Staffing analysis.



Records without site information should be classified as `Unallocated` rather than dropped.



## 7. Technology Stack



The planned technologies for the project include:



| Technology | Purpose |

|---|---|

| Python | Data processing and automation |

| Pandas | Data inspection and manipulation |

| DuckDB | Data storage and analytical queries |

| Parquet | Processed data storage format |

| Pandera | Data validation |

| Streamlit | Interactive dashboard development |

| Plotly | Data visualization |

| Docker | Consistent project environment |

| GitHub | Version control and team collaboration |

| GitHub Actions | Automated testing |



## 8. Expected Deliverables



The project is expected to produce:



1. Data processing pipeline.

2. Validated and processed datasets.

3. Weekly request position reports.

4. Monthly site statements.

5. Interactive Streamlit dashboard.

6. Data quality documentation.

7. Final client findings report.

8. Project testing and execution logs.

9. Release documentation.



## 9. Team Responsibilities



The project work is divided into the following technical areas:



1. **Loader:** Loads monthly CSV files into the processing pipeline.

2. **Checks:** Performs data-quality checks and validation.

3. **Warehouse:** Manages structured data storage using DuckDB.

4. **Measures:** Calculates SLA performance and penalty exposure.

5. **Dashboard:** Develops interactive charts and visualizations.

6. **Report:** Prepares findings, summaries, and documentation.



My preferred workstreams are Dashboard and Report, subject to mentor and team confirmation.



## 10. Project Workflow



The planned project workflow is:



1. Collect and inspect raw CSV files.

2. Perform data-quality analysis.

3. Define data-cleaning and validation rules.

4. Load and organize data into the warehouse.

5. Calculate SLA measures and penalty exposure.

6. Develop the interactive dashboard.

7. Prepare the findings report.

8. Test and validate the complete pipeline.

9. Present the final project deliverables.



## 11. Conclusion



CivicPulse aims to convert raw service request data into meaningful business insights.



Through data processing, validation, analytical calculations, visualization, and reporting, the project will help AEFS understand site performance, service delays, and penalty exposure.



**Current Project Status:** Initial data audit completed. Documentation and further investigation are in progress. Dashboard and Report workstream allocation is awaiting mentor confirmation.

