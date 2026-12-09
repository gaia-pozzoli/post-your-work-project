import time
import pandas as pd
import numpy as np

CITY_DATA = {
    'chicago': 'chicago.csv',
    'new york city': 'new_york_city.csv',
    'washington': 'washington.csv'
}

def get_filters():
    """
    Asks user to specify a city, month, and day to analyze.

    Returns:
        (str) city - name of the city to analyze
        (str) month - name of the month to filter by, or "all" to apply no month filter
        (str) day - name of the day of week to filter by, or "all" to apply no day filter
    """

    print('Hello! Let\'s explore some US bikeshare data!')

    # Get user input for city
    cities = ['chicago', 'new york city', 'washington']

    while True:
        city = input(
            '\nWould you like to see data for Chicago, New York City, or Washington?\n'
        ).strip().lower()

        if city in cities:
            break

        print('Invalid city. Please try again.')

    # Get user input for month
    months = [
        'all', 'january', 'february', 'march', 'april', 'may', 'june'
    ]

    while True:
        month = input(
            '\nWhich month? January, February, March, April, May, June, or all?\n'
        ).strip().lower()

        if month in months:
            break

        print('Invalid month. Please try again.')

    # Get user input for day of week
    days = [
        'all', 'monday', 'tuesday', 'wednesday', 'thursday', 'friday', 'saturday', 'sunday'
    ]

    while True:
        day = input(
            '\nWhich day? Monday, Tuesday, Wednesday, Thursday, Friday, Saturday, Sunday, or all?\n'
        ).strip().lower()

        if day in days:
            break

        print('Invalid day. Please try again.')

    print('-' * 40)

    return city, month, day


def load_data(city, month, day):
    """
    Loads data for the specified city and filters by month and day if applicable.

    Args:
        (str) city - name of the city to analyze
        (str) month - name of the month to filter by, or "all" to apply no month filter
        (str) day - name of the day of week to filter by, or "all" to apply no day filter

    Returns:
        df - Pandas DataFrame containing city data filtered by month and day
    """

    # Load data file into a dataframe
    df = pd.read_csv(CITY_DATA[city])

    # Convert the Start Time column to datetime
    df['Start Time'] = pd.to_datetime(df['Start Time'])

    # Extract month from Start Time
    df['month'] = df['Start Time'].dt.month

    # Extract day of week from Start Time
    df['day_of_week'] = df['Start Time'].dt.day_name()

    # Extract hour from Start Time
    df['hour'] = df['Start Time'].dt.hour

    # Filter by month if applicable
    if month != 'all':
        months = [
            'january', 'february', 'march', 'april', 'may', 'june'
        ]

        month = months.index(month) + 1
        df = df[df['month'] == month]

    # Filter by day of week if applicable
    if day != 'all':
        df = df[df['day_of_week'].str.lower() == day]

    return df


def time_stats(df):
    """
    Calculates and displays statistics about the most frequent
    travel times in the selected bikeshare dataset.

    The statistics include:
    - Most common month
    - Most common day of the week
    - Most common start hour

    Args:
        df (pandas.DataFrame): Filtered bikeshare data.
    """

    print('\nCalculating The Most Frequent Times of Travel...\n')
    start_time = time.time()

    # Check if the dataframe is empty
    if df.empty:
        print('No trips found for the selected filters.')
        return

    # Display the most common month
    most_common_month = df['month'].mode()[0]
    print('Most Common Month:', most_common_month)

    # Display the most common day of week
    most_common_day = df['day_of_week'].mode()[0]
    print('Most Common Day of Week:', most_common_day)

    # Display the most common start hour
    most_common_hour = df['hour'].mode()[0]
    print('Most Common Start Hour:', most_common_hour)

    print("\nThis took %s seconds." % (time.time() - start_time))
    print('-' * 40)


def station_stats(df):
    """
    Displays statistics about the most frequently used bike stations.

    The statistics include:
    - Most common start station
    - Most common end station
    - Most frequent combination of start and end stations

    Args:
        df (pandas.DataFrame): Filtered bikeshare trip data.
    """

    print('\nCalculating The Most Popular Stations and Trip...\n')
    start_time = time.time()

    # Check if the dataframe is empty
    if df.empty:
        print('No trips found for the selected filters.')
        return

    # Display most commonly used start station
    most_common_start = df['Start Station'].mode()[0]
    print('Most Common Start Station:', most_common_start)

    # Display most commonly used end station
    most_common_end = df['End Station'].mode()[0]
    print('Most Common End Station:', most_common_end)

    # Display most frequent combination of start and end stations
    most_common_trip = df.groupby(
        ['Start Station', 'End Station']
    ).size().idxmax()

    print('Most Frequent Trip:', most_common_trip)

    print("\nThis took %s seconds." % (time.time() - start_time))
    print('-' * 40)

def trip_duration_stats(df):
    """Displays statistics on the total and average trip duration."""

    print('\nCalculating Trip Duration...\n')
    start_time = time.time()

    # Check if the dataframe is empty
    if df.empty:
        print('No trips found for the selected filters.')
        return

    # Display total travel time
    total_travel_time = df['Trip Duration'].sum()
    print('Total Travel Time:', total_travel_time, 'seconds')

    # Display mean travel time
    mean_travel_time = df['Trip Duration'].mean()
    print('Mean Travel Time:', mean_travel_time, 'seconds')

    print("\nThis took %s seconds." % (time.time() - start_time))
    print('-' * 40)


def user_stats(df):
    """Displays statistics on bikeshare users."""

    print('\nCalculating User Stats...\n')
    start_time = time.time()

    # Check if the dataframe is empty
    if df.empty:
        print('No trips found for the selected filters.')
        return

    # Display counts of user types
    print('\nUser Types:')
    print(df['User Type'].value_counts())

    # Display counts of gender
    if 'Gender' in df.columns:
        print('\nGender Counts:')
        print(df['Gender'].value_counts())

    # Display earliest, most recent, and most common year of birth
    if 'Birth Year' in df.columns:
        print('\nBirth Year Statistics:')
        print('Earliest Birth Year:', df['Birth Year'].min())
        print('Most Recent Birth Year:', df['Birth Year'].max())
        print('Most Common Birth Year:', df['Birth Year'].mode()[0])

    print("\nThis took %s seconds." % (time.time() - start_time))
    print('-' * 40)

def main():
    while True:
        city, month, day = get_filters()
        df = load_data(city, month, day)

        time_stats(df)
        station_stats(df)
        trip_duration_stats(df)
        user_stats(df)

        restart = input('\nWould you like to restart? Enter yes or no.\n')
        if restart.strip().lower() != 'yes':
            break


if __name__ == "__main__":
	main()
