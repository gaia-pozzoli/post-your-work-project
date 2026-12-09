# Bikeshare Data Analysis

## Project Overview

This project was developed as part of the **Udacity Programming for Data Science with Python** program, specifically for the *Introduction to Version Control* module.

The project uses Python and pandas to analyze bike-sharing data from three US cities:

- Chicago
- New York City
- Washington

Users can interactively explore bike-sharing statistics by selecting a city and optionally filtering the data by month (January to June) and day of the week.

## Features

The program calculates and displays the following statistics:

- **Popular Travel Times:** Most common month, day of the week, and start hour.
- **Popular Stations and Trips:** Most frequently used start station, end station, and start-to-end station combination.
- **Trip Duration:** Total and average trip duration.
- **User Statistics:** Counts of user types and, where available, gender distribution and birth year statistics.

The application runs through a command-line interface and allows users to repeat the analysis using different filters.

## Requirements

- Python 3
- pandas

Create a virtual environment and install pandas inside it:

```
python3 -m venv venv
source venv/bin/activate
pip install pandas
```

Remember to activate the virtual environment (`source venv/bin/activate`) every time you open a new terminal before running the application.

## How to Run

1. Fork the Udacity repository to your GitHub account.
2. Clone your fork to your local machine.
3. Open a terminal and navigate to the project directory.
4. Ensure the required CSV datasets are available in the project directory.
5. Run the application:

   `python bikeshare_starter.py`

6. Follow the instructions displayed in the terminal:
   - Select a city: Chicago, New York City, or Washington.
   - Select a month from January to June, or `all`.
   - Select a day of the week, or `all`.
   - View the calculated statistics.
   - Repeat the analysis with different filters if desired.

## Dataset

The project uses bike-sharing datasets for Chicago, New York City, and Washington.

The datasets include:

- Trip start and end times
- Start and end stations
- Trip duration
- User types
- Gender and birth year, where available

The CSV files are excluded from version control through `.gitignore`.

## Project Structure

- `bikeshare_starter.py`: Main Python script containing the data loading, filtering, and statistical analysis functions.
- `README.md`: Project documentation.
- `.gitignore`: Defines files excluded from version control.
- CSV files: Bike-sharing datasets required to run the application.

## Troubleshooting

**Missing pandas library**

Install the required dependency:

`pip install pandas`

**Dataset not found**

Verify that the CSV files are located in the project directory and that their filenames match those specified in the Python script.

**Python command not recognized**

Ensure Python 3 is installed and available from the terminal. Depending on your system, use `python3` instead of `python`.

## Contributions

This project was developed for educational purposes as part of the Udacity program.

Suggestions and improvements can be submitted through GitHub issues or pull requests.

## Credits

- **Udacity:** Project instructions and starter code.
- **Bike-sharing datasets:** Data provided as part of the Udacity project.

## Date Created

December 2026