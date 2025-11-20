import pandas as pd
import os
from dotenv import load_dotenv



def process_excel_file(file_path):
    """
    Process the uploaded Excel file and extract test case information.

    Args:
        file_path (str): Path to the uploaded Excel file

    Returns:
        list: List of dictionaries containing test case information
    """
    try:
        # Load environment variables
        load_dotenv()
        # Get Excel path from .env, fallback to file_path argument
        excel_path = os.getenv("EXCEL_PATH", file_path)
        # Read the Excel file
        df = pd.read_excel(excel_path)
        print(df)  # Print the contents of the DataFrame

        # Check if the required columns exist
        required_columns = ['Test  ID ', 'Module', 'Descripition ', 'Steps ', 'Data input', 'Expected Result ']

        missing_columns = [col for col in required_columns if col not in df.columns]
        if missing_columns:
            raise ValueError(f"Excel file is missing required columns: {', '.join(missing_columns)}")

        # Convert DataFrame to list of dictionaries
        test_cases = df.to_dict('records')

        # Validate test cases
        validated_test_cases = []
        for idx, test_case in enumerate(test_cases):
            # Check if any required field is missing
            is_valid = True
            for field in required_columns:
                if pd.isna(test_case[field]) or test_case[field] == '':
                    is_valid = False
                    break

            if is_valid:
                # Ensure all fields are properly converted to strings
                for field in test_case:
                    if pd.isna(test_case[field]):
                        test_case[field] = ''
                    else:
                        test_case[field] = str(test_case[field])
                validated_test_cases.append(test_case)

        return validated_test_cases

    except Exception as e:
        
        raise



    
    
# if __name__ == "__main__":
#     # Example usage: will use EXCEL_PATH from .env if present
#     test_cases = process_excel_file("")
#     print(test_cases)