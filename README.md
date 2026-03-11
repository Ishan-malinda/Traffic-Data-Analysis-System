# Traffic Data Analysis System

![Python](https://img.shields.io/badge/Python-3.x-blue?logo=python&logoColor=white)
![License](https://img.shields.io/badge/License-MIT-green)

A comprehensive Python-based analytical tool designed to process, analyze, and visualize traffic pattern data from multiple junctions. This system provides deep insights into vehicle frequencies, types, and environmental impacts through automated CSV processing and interactive visualization.

## 🚀 Key Features

- **Automated Data Processing**: Efficiently parses large-scale CSV datasets with robust error handling and input validation.
- **Multidimensional Analysis**: Extracts critical metrics including:
  - Vehicle classification (Trucks, Electric Vehicles, Two-wheelers, etc.).
  - Speeding violation detection.
  - Directional traffic flow analysis.
  - Environmental impact monitoring (Rainfall correlations).
- **Interactive Visualization**: Features a custom-built Tkinter-based histogram system for hourly traffic comparisons between major junctions (`Elm Avenue` vs. `Hanley Highway`).
- **Reporting System**: Generates formatted console reports and persistent log files (`results.txt`) for historical tracking.
- **Scalable Architecture**: Support for sequential processing of multiple datasets in a single session.

## 🛠️ Tech Stack

- **Core**: Python 3
- **GUI & Visualization**: Tkinter
- **Data Source**: CSV (Comma Separated Values)

## 📁 Project Structure

- `part1.py`: Core analytical engine and data processing logic.
- `part2.py`: GUI implementation for comparative traffic visualization.
- `traffic_data*.csv`: Sample datasets for different survey dates.
- `results.txt`: Persistent output log for analysis reports.
- `Description of the GUI Layout.pdf`: Design documentation for the visualization interface.

## ⚙️ Installation & Usage

### Prerequisites
- Python 3.x installed on your system.

### Running the System
1. Clone the repository:
   ```bash
   git clone https://github.com/your-username/Traffic_Data_Analysis_System.git
   ```
2. Navigate to the directory:
   ```bash
   cd Traffic_Data_Analysis_System
   ```
3. Execute the main program:
   ```bash
   python part1.py
   ```

## 📊 Data Insights
The system expects CSV data with the following schema:
- Junction Name
- Date/Time
- Vehicle Type
- Speed/Speed Limit
- Weather Conditions

---
*Developed as part of a Python Programming Coursework to demonstrate proficiency in data structures, file I/O, and GUI development.*
