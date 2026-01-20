import pandas as pd
import numpy as np                        


def transformcolnames(input_dataframe):
    """
    Summary:
    Converts dataframe column names to lower but strips of white spaces and removes spaces 
    Returns:
    Returns lower/stripped and removed spaces in column names
    
    """
    input_dataframe.columns = input_dataframe.columns.str.strip().str.lower().str.replace(" ", "_")
    return input_dataframe
    