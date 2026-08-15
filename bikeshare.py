"""
Bikeshare Project
This script analyzes bike share data for Chicago, New York City, and Washington.
It allows the user to filter the data by city, month, and day, then displays
descriptive statistics about bike share usage.
"""

import time
import pandas as pd
import numpy as np

# Dictionary mapping city names to their corresponding CSV data files
CITY_DATA_FILES = {
    'chicago': 'chicago.csv',
    'new york city': 'new_york_city.csv',
    'washington': 'washington.csv'
}


def get_filters():
    """
    Asks the user to specify a city, month, and day to analyze.

    Returns:
        (str) city - name of the city to analyze
        (str) month - name of the month to filter by, or "all" to apply no month filter
        (str) day - name of the day of week to filter by, or "all" to apply no day filter
    """
    print('Hello! Let\'s explore some US bikeshare data!')

    # Get user input for city (chicago, new york city, washington)
    valid_cities = CITY_DATA_FILES.keys()
    city = input("\nWhich city would you like to explore? Chicago, New York City, or Washington?\n").lower()
    while city not in valid_cities:
        print("Sorry, I didn't catch that. Try again.")
        city = input("\nWhich city would you like to explore? Chicago, New York City, or Washington?\n").lower()

    month = ''
    months = ['january', 'february', 'march', 'april', 'may', 'june', 'all']
    while month not in months:
        month = input("\nWhich month? January, February, March, April, May, June, or 'all'?\n").lower()
        if month not in months:
            print("Sorry, I didn't catch that. Try again.")

    day = ''
    days = ['monday', 'tuesday', 'wednesday', 'thursday', 'friday', 'saturday', 'sunday', 'all']
    while day not in days:
        day = input("\nWhich day? Please type a day (e.g., Monday) or 'all'.\n").lower()
        if day not in days:
            print("Sorry, I didn't catch that. Try again.")

    print('-' * 40)
    return city, month, day


def load_data(city, month, day):
    df = pd.read_csv(CITY_DATA_FILES[city])
    df['Start Time'] = pd.to_datetime(df['Start Time'])
    df['month'] = df['Start Time'].dt.month
    df['day_of_week'] = df['Start Time'].dt.day_name()

    if month != 'all':
        months = ['january', 'february', 'march', 'april', 'may', 'june']
        month = months.index(month) + 1
        df = df[df['month'] == month]

    if day != 'all':
        df = df[df['day_of_week'] == day.title()]

    return df


def time_stats(df):
    print('\nCalculating The Most Frequent Times of Travel...\n')
    start_time = time.time()

    popular_month = df['month'].mode()[0]
    print('Most Popular Month:', popular_month)

    popular_day = df['day_of_week'].mode()[0]
    print('Most Popular Day:', popular_day)

    df['hour'] = df['Start Time'].dt.hour
    popular_hour = df['hour'].mode()[0]
    print('Most Popular Start Hour:', popular_hour)

    print("\nThis took %s seconds." % (time.time() - start_time))
    print('-' * 40)


def station_stats(df):
    print('\nCalculating The Most Popular Stations and Trip...\n')
    start_time = time.time()

    popular_start_station = df['Start Station'].mode()[0]
    print('Most Popular Start Station:', popular_start_station)

    popular_end_station = df['End Station'].mode()[0]
    print('Most Popular End Station:', popular_end_station)

    df['combination'] = df['Start Station'] + " to " + df['End Station']
    popular_combination = df['combination'].mode()[0]
    print('Most Popular Trip:', popular_combination)

    print("\nThis took %s seconds." % (time.time() - start_time))
    print('-' * 40)


def main():
    while True:
        city, month, day = get_filters()
        df = load_data(city, month, day)

        time_stats(df)
        station_stats(df)

        restart = input('\nWould you like to restart? Enter yes or no.\n')
        if restart.lower() != 'yes':
            break


if __name__ == "__main__":
    main()