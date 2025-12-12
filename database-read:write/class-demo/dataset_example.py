#---------------------------------------------------------------------------
# This program shows an example solution for the assignment:
# Write and read large datasets using at least one Python package.
#
# What this program does:
# 1. Create a large CSV file with many rows of fake fitness data.
# 2. Reads the CSV file using pandas package
# 3. Format and data by adding a new column and cleaning up values.
# 4. Display results in a user - freindly way.
#
# Notes:
# Make sure you install the package before we use it.
# install pandas : pip install pandas
#---------------------------------------------------------------------------

import random
# import csv package for CSV file handling
import csv
# import os package for file handling
import os
# Import pandas package for data manipulation
import pandas as pd

# Function to create a large CSV file with fake fitness data
def create_large_dataset(file_name, num_rows=10000):

    # Create and open the CSV file for writing
    with open(file_name, mode='w', newline="") as csv_file:
        # create a CSV writer object to help write data to the file
        writer = csv.writer(csv_file)

        # write the header row
        writer.writerow(["user_id","day_number","steps","minutes_active"])

        # Generate fake data
        for i in range(1, num_rows + 1): 
            # this will create user ids from user_1 to user_50
            user_id = f"user_{(i % 50) + 1}"

            # generate day numbers from 1 to 365
            day_number = i 

            # generate random steps between 1000 and 20000
            steps = random.randint(1000, 20000)

            # generate random minutes active between 0 and 100
            minutes_active = random.randint(0, 100)

            # write the row to the CSV file
            writer.writerow([user_id, day_number, steps, minutes_active])

    # After we exit the with block, the file is saved and closed
    print(f"[INFO] created large dataset: '{file_name}' with {num_rows} rows." )


def load_dataset(file_name):
# Read the CSV file using pandas
    # data frames referered to as df
    df = pd.read_csv(file_name)

    # print message so the user knows the file was loaded
    print(f"\n[INFO] Loaded dataset from '{file_name}'.") 

    return df

            
#-----------------------------------------------------------
# step 4 define function to format and enrich data 
#-----------------------------------------------------------
def format_dataset(df):
    # format the dataset and add new column
    # create new column called activity_level for steps
    # ensure column names are readable
    
    # column names
    df = df.rename(
        columns={
            "user_id": "UserID",
            "day_number": "DayNumber",
            "steps": "Steps",
            "minutes_active": "MinutesActive"
        }
    )

    # Next, we create a helper function to categorize the activity level
    def categorize_activity(steps_value):

        # categorize based on steps
        if steps_value < 5000:
            return "Low"
        elif steps_value < 10000:
            return "Moderate"
        else:
            return "High"

    # apply the categories to our df and create new column    
    df["ActivityLevel"] = df["Steps"].apply(categorize_activity)    
    # return the formatted dataframe
    return df

def display_results(df):

    print("\n===============================")
    print("SAMPLE OF FORMATTED DATA:")
    print("===============================")

    print(df.head(10))  # display first 10 rows


    print("\n===============================")
    print("SUMMARY STATISTICS:")
    print("===============================")

    print(df.describe()) # display summary statistics

    print("\n===============================")
    print("ACTIVITY LEVEL COUNTS:")
    print("===============================")

    print(df["ActivityLevel"].value_counts()) # display counts of each activity level

    print("\n[INFO ] Display complete. You have successfully read and formatted a large dataset.")

#-------------------------------------------------------------------------------------------------------
def main():

    # Step 1: Create a large dataset
    file_name = "large_fitness_data.csv"

    print("\n===============================")
    print("LARGE FITNESS TRACKER DATASET")
    print("===============================")

    # Check if the file already exists to avoid overwriting
    if not os.path.exists(file_name):
        print(f"\n[INFO] '{file_name}' not found. Creating a new large dataset...")
        create_large_dataset(file_name, num_rows=10000) # create dataset with 10,000 rows
    # else, inform the user that we are using the existing file
    else:
        print(f"[INFO] found existing file '{file_name}'. Using existing dataset.")

    # load the dataset from the CSV file
    df = load_dataset(file_name)

    # format the dataset 
    df_formatted = format_dataset(df)

    display_results(df_formatted)

    print("\n[PROGRAM COMPLETE] Thank you for using the large dataset program.")

if __name__ == "__main__":
    main()
