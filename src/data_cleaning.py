#Purpose: Clean raw data to output a CSV code that is ready to analyze.
import pandas as pd
#load raw data sales from CSV 
#Function to load the raw sales data into a DataFrame (Copilot assisted)
def load_data(file_path: str) -> pd.DataFrame:
    df = pd.read_csv(file_path)
    return df

#Function to clean/standardize column names (Copilot assisted)
def clean_column_names(df: pd.DataFrame) -> pd.DataFrame:
    df.columns = (
        df.columns
        .str.strip()
        .str.lower()
        .str.replace(" ", "_")
        .str.replace("-", "_")  # my modification
    )

    #Rename qty to quantity
    if "qty" in df.columns and "quantity" not in df.columns:
        df = df.rename(columns={"qty": "quantity"})

    #Strip extra whitespace and quotes
    if "prodname" in df.columns:
        df["prodname"] = df["prodname"].astype(str).str.strip().str.replace('"', "")
    if "category" in df.columns:
        df["category"] = df["category"].astype(str).str.strip().str.replace('"', "")

    return df

#Function to handle missing values in key numeric columns.
#Copilot assisted:drop rows with missing price or quantity values.
def handle_missing_values(df: pd.DataFrame) -> pd.DataFrame:
    # Only include columns that actually exist to avoid KeyError
    subset_cols = [col for col in ['price', 'quantity'] if col in df.columns]
    if subset_cols:
        df = df.dropna(subset=subset_cols)
    return df

#Function to remove rows with invalid numeric values.
#Drop rows where price or quantity is negative.
def remove_invalid_rows(df: pd.DataFrame) -> pd.DataFrame:
    # Convert to numeric
    if 'price' in df.columns:
        df['price'] = pd.to_numeric(df['price'], errors='coerce')
    if 'quantity' in df.columns:
        df['quantity'] = pd.to_numeric(df['quantity'], errors='coerce')

    # Drop rows with negative values
    if 'price' in df.columns:
        df = df[df['price'] >= 0]
    if 'quantity' in df.columns:
        df = df[df['quantity'] >= 0]

    return df

if __name__ == "__main__":
    #define file paths for raw and cleaned data
    raw_data_path = "data/raw/sales_data_raw.csv"   # fixed filename
    cleaned_data_path = "data/processed/sales_data_cleaned.csv"   # fixed folder name

    #run the full cleaning process
    df = load_data(raw_data_path)
    df = clean_column_names(df)
    df = handle_missing_values(df)
    df = remove_invalid_rows(df)   # fixed function name

    #save the cleaned data to a new CSV file
    df.to_csv(cleaned_data_path, index=False)

    #preview in the terminal
    print("Cleaned data preview:")
    print(df.head())

