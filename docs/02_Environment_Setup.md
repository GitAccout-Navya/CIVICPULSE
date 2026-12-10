# CivicPulse – Environment Setup Documentation



## 1. Introduction



This document explains the development environment setup for the CivicPulse project.



We use Python and a virtual environment to manage project dependencies and execute the data-processing scripts.



## 2. Development Environment



| Component | Details |

|---|---|

| Operating System | Windows 11 |

| Programming Language | Python |

| Python Version | 3.12.10 |

| Code Editor | Visual Studio Code |

| Terminal | PowerShell |

| Virtual Environment | Python venv |

| Version Control | Git |



## 3. Project Directory



The main project directory is:



`C:UserssharvDownloadsCivicPulse`



The project contains the following important folders and files:



- `.venv` – Python virtual environment.

- `.github` – GitHub Actions workflow configuration.

- `data/raw` – Original monthly CSV files.

- `data/staging` – Intermediate data storage.

- `data/processed` – Processed data storage.

- `data/rejected` – Records set aside during validation.

- `docs` – Project documentation.

- `main.py` – Main project execution file.

- `requirements.txt` – Required Python libraries.

- `Dockerfile` – Docker configuration.



## 4. Python Virtual Environment



A Python virtual environment is an isolated environment used to manage dependencies for a particular project.



We created the virtual environment using:



```powershell

py -3.12 -m venv .venv

```



**Purpose:**

- Keeps project libraries separate from the system Python installation.

- Helps avoid dependency conflicts.

- Provides a consistent development environment.



## 5. Activating the Virtual Environment



We activated the environment using:



```powershell

..venvScriptsActivate.ps1

```



After activation, PowerShell displays:



`(.venv)`



This indicates that the project's virtual environment is active.



## 6. Installing Required Libraries



The project dependencies are listed in `requirements.txt`.



We installed them using:



```powershell

pip install -r requirements.txt

```



The following libraries are included:



| Library | Purpose |

|---|---|

| Pandas | Data manipulation and analysis |

| DuckDB | Analytical database operations |

| PyArrow | Working with Parquet data |

| Pandera | Data validation |

| Streamlit | Dashboard development |

| Plotly | Interactive visualizations |

| Pytest | Testing Python code |



## 7. Verifying Library Installation



We checked whether the required libraries were imported successfully using:



```powershell

python -c "import pandas, duckdb, pyarrow, pandera, streamlit, plotly, pytest; print('All CivicPulse libraries imported successfully!')"

```



**Result:** All required library imports completed successfully.



## 8. Running Python Scripts



Python scripts can be executed from the VS Code PowerShell terminal.



Example:



```powershell

python inspect_data.py

```



This executes the selected Python script and displays its output in the terminal.



## 9. Tools Used



- **VS Code:** Writing and editing Python scripts and documentation.

- **PowerShell:** Running commands and Python scripts.

- **Python:** Data inspection and processing.

- **Git:** Tracking project changes and collaborating with the team.

- **Docker:** Planned for running the project in a consistent environment.



## 10. Conclusion



The CivicPulse Python development environment was successfully configured.



The virtual environment was created and activated, the required libraries were installed, and library imports were verified.



The environment is ready for further development and data-processing activities.



**Current Status:** Environment setup and dependency verification completed.

