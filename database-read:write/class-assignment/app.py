#-----------------
# Reading the CSV file using pandas
#-----------------
# Author david shamas 
# worked on this with jerrod bolton 

# Import pandas package for data manipulation
import pandas as pd

# Function to load CSV file into pandas data frame
def load_dataset(file_name):
    # Read the CSV file using pandas and store in df variable
    df = pd.read_csv(file_name)
    # Print confirmation message to user
    print(f"\n[INFO] Loaded dataset from '{file_name}'.") 
    # Return the loaded dataframe
    return df


# Function to display statistics from the dataframe
def display_statistics(df):
    # print 10 rows of the dataframe
    print("\n===============================")
    print("print the first 10 rows of the dataframe:")
    print(df.head(11))
    print("\n===============================")


# Check if script is run directly (not imported)
if __name__ == "__main__":
    # Set the CSV file name
    file_name = "salaries.csv"
    # Load the dataset
    df = load_dataset(file_name)
    # Display statistics from the dataframe
    display_statistics(df)
