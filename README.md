# Space Mission Log

> [!IMPORTANT]
> This repository is a standalone extraction of **Project 1, Deliverable 5** from the original
> [UCR-ECCI-MM/proyectos-indecidibles](https://github.com/UCR-ECCI-MM/proyectos-indecidibles)
> repository. The original repository is the source of this project and its history.

## Overview

Space Mission Log is a Python desktop application that reads a text-based mission log,
parses its contents, and presents the resulting information in a graphical interface.
It integrates the data structures developed throughout the earlier project deliverables.

The application provides:

- General mission metrics
- Mission filtering and listing
- Charts based on mission data
- Resource summaries
- User-based analysis
- Error reporting for invalid mission-log entries

Two sample mission logs are included:

- `src/bitacora_misiones_10000.txt`: a full mission dataset
- `src/bitacora_misiones_5_error.txt`: a dataset containing five errors

## Project structure

```text
.
├── src/
│   ├── data/
│   │   ├── mission_lexer.py          # Token and lexical-analysis rules
│   │   └── mission_parser.py         # Grammar and parsing rules
│   ├── domain/
│   │   ├── get_mission_count.py      # Calculates general mission metrics
│   │   ├── get_mission_filter.py     # Filters missions
│   │   ├── get_mission_pair.py       # Builds data pairs for charts
│   │   ├── get_mission_resources.py  # Extracts mission resources
│   │   ├── get_missions.py           # Processes and extracts missions from a log
│   │   └── mission.py                # Mission data model
│   ├── presentation/
│   │   ├── app_tab.py                # Base class for application tabs
│   │   ├── app_tab_handler.py        # Tab manager
│   │   ├── chart_tab.py              # Charts tab
│   │   ├── file_selector_window.py   # Mission-log file selector
│   │   ├── filter_tab.py             # Mission filters tab
│   │   ├── general_metrics_tab.py    # General metrics tab
│   │   ├── mission_list_tab.py       # Mission list tab
│   │   ├── missions_app.py           # Main application class
│   │   ├── resources_tab.py          # Resources tab
│   │   └── users_tab.py              # User analysis tab
│   ├── bitacora_misiones_10000.txt
│   ├── bitacora_misiones_5_error.txt
│   └── main.py                       # Application entry point
├── Makefile
└── README.md
```

## Requirements

- Python 3.7 or later
- Tkinter
- [PLY](https://www.dabeaz.com/ply/)
- Matplotlib
- NumPy
- Make (optional)

## Running the application

Using Make:

```bash
make run
```

Or run it directly:

```bash
python3 src/main.py
```

After the application starts, select a mission-log text file. The application parses
the file and displays the available mission data and analyses. Invalid entries are
reported in a dialog.

Additional Make targets:

```bash
make clean
make help
```

## Credits

This project was created by:

- Josué Amador
- Isaías Alfaro
- Anthony Sánchez

Special thanks to Professor Maureen Murillo for her guidance.

For the original project context and source, visit
[UCR-ECCI-MM/proyectos-indecidibles](https://github.com/UCR-ECCI-MM/proyectos-indecidibles).
