"""
Data Immersion & Wrangling Script
ApexPlanet Software Pvt. Ltd. - Data Analytics Internship
Task 1: Data Access, Familiarity, and Cleaning

Author: Vedant Kulkarni
Date: December 2026
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import warnings
from pathlib import Path

warnings.filterwarnings('ignore')

# Set visualization style
sns.set_style('whitegrid')
plt.rcParams['figure.figsize'] = (12, 6)

class DataWrangler:
    """
    A class to handle data loading, profiling, quality assessment, and cleaning
    for the ApexPlanet sales dataset.
    """
    
    def __init__(self, file_path):
        """
        Initialize the DataWrangler with the dataset path.
        
        Parameters:
        -----------
        file_path : str
            Path to the Excel dataset file
        """
        self.file_path = file_path
        self.df_original = None
        self.df = None
        self.data_quality_issues = {}
        
    def load_data(self):
        """Load the dataset from Excel file."""
        print("=" * 80)
        print("LOADING DATASET")
        print("=" * 80)
        
        try:
            self.df_original = pd.read_excel(
                self.file_path, 
                sheet_name='Sales_Dataset',
                engine='openpyxl'
            )
            self.df = self.df_original.copy()
            print(f"✓ Dataset loaded successfully!")
            print(f"✓ Total Records: {len(self.df)}")
            print(f"✓ Total Columns: {len(self.df.columns)}")
            print(f"✓ Columns: {list(self.df.columns)}")
            return True
        except FileNotFoundError:
            print(f"✗ Error: File not found at {self.file_path}")
            print("Please ensure the dataset is placed in the data/raw/ folder.")
            return False
        except Exception as e:
            print(f"✗ Error loading dataset: {str(e)}")
            return False
    
    def inspect_data(self):
        """Perform initial data inspection."""
        print("\n" + "=" * 80)
        print("DATA INSPECTION")
        print("=" * 80)
        
        print("\n--- First 5 Rows ---")
        print(self.df.head())
        
        print("\n--- Dataset Information ---")
        print(self.df.info())
        
        print("\n--- Statistical Summary ---")
        print(self.df.describe(include='all'))
        
        print("\n--- Data Types ---")
        for col in self.df.columns:
            print(f"{col}: {self.df[col].dtype}")
    
    def create_data_dictionary(self):
        """Create a comprehensive data dictionary."""
        print("\n" + "=" * 80)
        print("CREATING DATA DICTIONARY")
        print("=" * 80)
        
        # Define data dictionary information
        data_dict = {
            'Column_Name': [],
            'Description': [],
            'Data_Type': [],
            'Example_Value': [],
            'Business_Relevance': [],
            'Missing_Values_Count': [],
            'Missing_Values_Percentage': []
        }
        
        column_descriptions = {
            'Order_ID': 'Unique identifier for each order transaction',
            'Order_Date': 'Date when the order was placed',
            'Customer_ID': 'Unique identifier for each customer',
            'Customer_Name': 'Full name of the customer',
            'Age': 'Age of the customer in years',
            'Gender': 'Gender of the customer (Male/Female)',
            'City': 'City where the customer is located',
            'Product': 'Name of the product purchased',
            'Category': 'Product category classification',
            'Quantity': 'Number of units purchased',
            'Unit_Price': 'Price per unit of the product',
            'Total_Sales': 'Total sales amount (Quantity × Unit_Price)'
        }
        
        business_relevance = {
            'Order_ID': 'Critical for tracking individual transactions and preventing duplicates',
            'Order_Date': 'Essential for time-series analysis, trend identification, and seasonality patterns',
            'Customer_ID': 'Enables customer segmentation, lifetime value analysis, and repeat purchase tracking',
            'Customer_Name': 'Supports customer relationship management and personalized marketing',
            'Age': 'Key demographic variable for age-based segmentation and targeted campaigns',
            'Gender': 'Important for gender-based product preferences and marketing strategies',
            'City': 'Enables geographical analysis, regional performance tracking, and logistics optimization',
            'Product': 'Identifies product-specific sales patterns and inventory requirements',
            'Category': 'Supports category-level performance analysis and product portfolio management',
            'Quantity': 'Critical for inventory management, demand forecasting, and bulk purchase analysis',
            'Unit_Price': 'Essential for pricing strategy analysis and revenue calculations',
            'Total_Sales': 'Primary metric for revenue analysis and business performance measurement'
        }
        
        for col in self.df.columns:
            data_dict['Column_Name'].append(col)
            data_dict['Description'].append(column_descriptions.get(col, 'N/A'))
            data_dict['Data_Type'].append(str(self.df[col].dtype))
            
            # Get example value (first non-null value)
            example = self.df[col].dropna().iloc[0] if not self.df[col].dropna().empty else 'N/A'
            data_dict['Example_Value'].append(str(example))
            
            data_dict['Business_Relevance'].append(business_relevance.get(col, 'N/A'))
            
            missing_count = self.df[col].isnull().sum()
            missing_pct = (missing_count / len(self.df)) * 100
            data_dict['Missing_Values_Count'].append(missing_count)
            data_dict['Missing_Values_Percentage'].append(f"{missing_pct:.2f}%")
        
        # Create DataFrame
        dict_df = pd.DataFrame(data_dict)
        
        # Save to Excel
        output_path = Path('reports/data_dictionary.xlsx')
        dict_df.to_excel(output_path, index=False, engine='openpyxl')
        
        print(f"✓ Data Dictionary created and saved to {output_path}")
        print("\n--- Data Dictionary Preview ---")
        print(dict_df.to_string(index=False))
        
        return dict_df
    
    def assess_data_quality(self):
        """Comprehensive data quality assessment."""
        print("\n" + "=" * 80)
        print("DATA QUALITY ASSESSMENT")
        print("=" * 80)
        
        issues = {}
        
        # 1. Missing Values Analysis
        print("\n--- Missing Values Analysis ---")
        missing_data = self.df.isnull().sum()
        missing_pct = (missing_data / len(self.df)) * 100
        missing_df = pd.DataFrame({
            'Column': missing_data.index,
            'Missing_Count': missing_data.values,
            'Missing_Percentage': missing_pct.values
        })
        missing_df = missing_df[missing_df['Missing_Count'] > 0].sort_values(
            'Missing_Count', ascending=False
        )
        
        if not missing_df.empty:
            print(missing_df.to_string(index=False))
            issues['missing_values'] = missing_df
        else:
            print("✓ No missing values found")
        
        # 2. Duplicate Records Analysis
        print("\n--- Duplicate Records Analysis ---")
        
        # Exact duplicates (all columns identical)
        exact_duplicates = self.df.duplicated().sum()
        print(f"Exact Duplicate Rows: {exact_duplicates}")
        
        if exact_duplicates > 0:
            issues['exact_duplicates'] = exact_duplicates
            print(f"⚠ Found {exact_duplicates} exact duplicate rows")
        else:
            print("✓ No exact duplicate rows found")
        
        # Duplicate Order IDs (may be legitimate or erroneous)
        duplicate_order_ids = self.df['Order_ID'].duplicated().sum()
        print(f"\nDuplicate Order IDs: {duplicate_order_ids}")
        
        if duplicate_order_ids > 0:
            issues['duplicate_order_ids'] = duplicate_order_ids
            print(f"⚠ Found {duplicate_order_ids} duplicate Order IDs")
            
            # Investigate duplicate Order IDs
            dup_orders = self.df[self.df['Order_ID'].duplicated(keep=False)].sort_values('Order_ID')
            print("\n--- Sample of Duplicate Order IDs ---")
            print(dup_orders.head(10).to_string(index=False))
        else:
            print("✓ All Order IDs are unique")
        
        # 3. Data Type Issues
        print("\n--- Data Type Analysis ---")
        print("Current Data Types:")
        for col in self.df.columns:
            print(f"  {col}: {self.df[col].dtype}")
        
        # Check if Order_Date is in datetime format
        if self.df['Order_Date'].dtype != 'datetime64[ns]':
            issues['order_date_type'] = 'Order_Date is not in datetime format'
            print("⚠ Order_Date needs to be converted to datetime format")
        
        # 4. Numerical Validation
        print("\n--- Numerical Data Validation ---")
        
        # Age validation
        if 'Age' in self.df.columns:
            age_stats = self.df['Age'].describe()
            print(f"\nAge Statistics:")
            print(f"  Min: {age_stats['min']}")
            print(f"  Max: {age_stats['max']}")
            print(f"  Mean: {age_stats['mean']:.2f}")
            print(f"  Median: {self.df['Age'].median()}")
            
            invalid_ages = self.df[(self.df['Age'] < 0) | (self.df['Age'] > 120)]['Age'].count()
            if invalid_ages > 0:
                issues['invalid_ages'] = invalid_ages
                print(f"⚠ Found {invalid_ages} records with invalid age values")
        
        # Quantity validation
        if 'Quantity' in self.df.columns:
            invalid_qty = self.df[self.df['Quantity'] <= 0]['Quantity'].count()
            if invalid_qty > 0:
                issues['invalid_quantity'] = invalid_qty
                print(f"⚠ Found {invalid_qty} records with invalid quantity values (<= 0)")
        
        # Unit_Price validation
        if 'Unit_Price' in self.df.columns:
            invalid_price = self.df[self.df['Unit_Price'] <= 0]['Unit_Price'].count()
            if invalid_price > 0:
                issues['invalid_price'] = invalid_price
                print(f"⚠ Found {invalid_price} records with invalid unit price values (<= 0)")
        
        # Total_Sales validation (should equal Quantity × Unit_Price)
        if all(col in self.df.columns for col in ['Quantity', 'Unit_Price', 'Total_Sales']):
            self.df['Calculated_Total'] = self.df['Quantity'] * self.df['Unit_Price']
            # Allow small floating point differences
            mismatched = np.abs(self.df['Total_Sales'] - self.df['Calculated_Total']) > 0.01
            mismatched_count = mismatched.sum()
            
            if mismatched_count > 0:
                issues['total_sales_mismatch'] = mismatched_count
                print(f"⚠ Found {mismatched_count} records where Total_Sales ≠ Quantity × Unit_Price")
            else:
                print("✓ All Total_Sales calculations are correct")
            
            self.df.drop('Calculated_Total', axis=1, inplace=True)
        
        # 5. Outlier Detection
        print("\n--- Outlier Detection ---")
        numerical_cols = ['Age', 'Quantity', 'Unit_Price', 'Total_Sales']
        
        for col in numerical_cols:
            if col in self.df.columns:
                Q1 = self.df[col].quantile(0.25)
                Q3 = self.df[col].quantile(0.75)
                IQR = Q3 - Q1
                lower_bound = Q1 - 1.5 * IQR
                upper_bound = Q3 + 1.5 * IQR
                
                outliers = self.df[(self.df[col] < lower_bound) | (self.df[col] > upper_bound)]
                outlier_count = len(outliers)
                
                if outlier_count > 0:
                    print(f"\n{col}:")
                    print(f"  Outliers detected: {outlier_count} ({outlier_count/len(self.df)*100:.2f}%)")
                    print(f"  Range: [{lower_bound:.2f}, {upper_bound:.2f}]")
                    print(f"  Outlier values range: [{outliers[col].min():.2f}, {outliers[col].max():.2f}]")
                    issues[f'{col}_outliers'] = outlier_count
        
        # 6. Categorical Data Consistency
        print("\n--- Categorical Data Consistency ---")
        categorical_cols = ['Gender', 'City', 'Product', 'Category', 'Customer_Name']
        
        for col in categorical_cols:
            if col in self.df.columns:
                unique_count = self.df[col].nunique()
                print(f"\n{col}: {unique_count} unique values")
                
                # Check for inconsistent formatting (leading/trailing spaces)
                if self.df[col].dtype == 'object':
                    spaces_found = (self.df[col].str.strip() != self.df[col]).sum()
                    if spaces_found > 0:
                        issues[f'{col}_whitespace'] = spaces_found
                        print(f"⚠ Found {spaces_found} values with leading/trailing whitespace")
        
        self.data_quality_issues = issues
        return issues
    
    def visualize_data_quality(self):
        """Create visualizations for data quality assessment."""
        print("\n" + "=" * 80)
        print("CREATING DATA QUALITY VISUALIZATIONS")
        print("=" * 80)
        
        # 1. Missing Values Visualization
        missing_data = self.df.isnull().sum()
        if missing_data.sum() > 0:
            plt.figure(figsize=(10, 6))
            missing_data[missing_data > 0].sort_values(ascending=True).plot(kind='barh', color='salmon')
            plt.xlabel('Number of Missing Values')
            plt.ylabel('Column Name')
            plt.title('Missing Values by Column', fontsize=14, fontweight='bold')
            plt.tight_layout()
            plt.savefig('visualizations/missing_values.png', dpi=300, bbox_inches='tight')
            plt.close()
            print("✓ Missing values visualization saved")
        
        # 2. Numerical Distributions
        numerical_cols = ['Age', 'Quantity', 'Unit_Price', 'Total_Sales']
        fig, axes = plt.subplots(2, 2, figsize=(14, 10))
        fig.suptitle('Distribution of Numerical Variables', fontsize=16, fontweight='bold')
        
        for idx, col in enumerate(numerical_cols):
            if col in self.df.columns:
                ax = axes[idx // 2, idx % 2]
                self.df[col].hist(bins=30, ax=ax, color='skyblue', edgecolor='black')
                ax.set_xlabel(col)
                ax.set_ylabel('Frequency')
                ax.set_title(f'Distribution of {col}')
        
        plt.tight_layout()
        plt.savefig('visualizations/numerical_distributions.png', dpi=300, bbox_inches='tight')
        plt.close()
        print("✓ Numerical distributions visualization saved")
        
        # 3. Outlier Analysis using Boxplots
        fig, axes = plt.subplots(2, 2, figsize=(14, 10))
        fig.suptitle('Outlier Analysis - Boxplots', fontsize=16, fontweight='bold')
        
        for idx, col in enumerate(numerical_cols):
            if col in self.df.columns:
                ax = axes[idx // 2, idx % 2]
                self.df.boxplot(column=col, ax=ax, patch_artist=True,
                               boxprops=dict(facecolor='lightgreen'),
                               medianprops=dict(color='red', linewidth=2))
                ax.set_ylabel(col)
                ax.set_title(f'{col} - Outlier Detection')
        
        plt.tight_layout()
        plt.savefig('visualizations/outlier_analysis.png', dpi=300, bbox_inches='tight')
        plt.close()
        print("✓ Outlier analysis visualization saved")
    
    def clean_data(self):
        """Perform data cleaning based on quality assessment."""
        print("\n" + "=" * 80)
        print("DATA CLEANING PROCESS")
        print("=" * 80)
        
        cleaning_log = []
        
        # Store initial statistics
        initial_rows = len(self.df)
        
        # 1. Handle Missing Values
        print("\n--- Handling Missing Values ---")
        
        # Missing Age: Use median imputation (robust to outliers)
        if 'Age' in self.df.columns and self.df['Age'].isnull().sum() > 0:
            missing_age_count = self.df['Age'].isnull().sum()
            age_median = self.df['Age'].median()
            self.df['Age'].fillna(age_median, inplace=True)
            print(f"✓ Filled {missing_age_count} missing Age values with median: {age_median}")
            cleaning_log.append(f"Imputed {missing_age_count} missing Age values using median ({age_median})")
        
        # Missing City: Use mode imputation (most frequent city)
        if 'City' in self.df.columns and self.df['City'].isnull().sum() > 0:
            missing_city_count = self.df['City'].isnull().sum()
            city_mode = self.df['City'].mode()[0]
            self.df['City'].fillna(city_mode, inplace=True)
            print(f"✓ Filled {missing_city_count} missing City values with mode: {city_mode}")
            cleaning_log.append(f"Imputed {missing_city_count} missing City values using mode ({city_mode})")
        
        # Check for other missing values
        remaining_missing = self.df.isnull().sum().sum()
        if remaining_missing > 0:
            print(f"⚠ {remaining_missing} missing values remain in dataset")
            print(self.df.isnull().sum()[self.df.isnull().sum() > 0])
        
        # 2. Remove Exact Duplicate Rows
        print("\n--- Removing Duplicate Records ---")
        duplicate_count = self.df.duplicated().sum()
        
        if duplicate_count > 0:
            self.df.drop_duplicates(inplace=True, keep='first')
            print(f"✓ Removed {duplicate_count} exact duplicate rows")
            cleaning_log.append(f"Removed {duplicate_count} exact duplicate rows")
        else:
            print("✓ No exact duplicate rows to remove")
        
        # Investigate duplicate Order IDs
        dup_order_ids = self.df[self.df['Order_ID'].duplicated(keep=False)]
        if len(dup_order_ids) > 0:
            print(f"\n⚠ Note: {self.df['Order_ID'].duplicated().sum()} duplicate Order IDs remain")
            print("These may represent legitimate separate transactions with the same ID.")
            print("Manual review recommended for production systems.")
            cleaning_log.append(f"Duplicate Order IDs preserved for manual review: {self.df['Order_ID'].duplicated().sum()}")
        
        # 3. Data Type Conversion
        print("\n--- Data Type Standardization ---")
        
        # Convert Order_Date to datetime
        if 'Order_Date' in self.df.columns:
            if self.df['Order_Date'].dtype != 'datetime64[ns]':
                self.df['Order_Date'] = pd.to_datetime(self.df['Order_Date'], errors='coerce')
                print("✓ Converted Order_Date to datetime format")
                cleaning_log.append("Converted Order_Date to datetime format")
        
        # Ensure numerical columns have correct types
        numerical_columns = ['Age', 'Quantity', 'Unit_Price', 'Total_Sales']
        for col in numerical_columns:
            if col in self.df.columns:
                self.df[col] = pd.to_numeric(self.df[col], errors='coerce')
        
        print("✓ Numerical columns standardized")
        
        # 4. Text Standardization
        print("\n--- Text Data Standardization ---")
        
        categorical_cols = ['Gender', 'City', 'Product', 'Category', 'Customer_Name']
        for col in categorical_cols:
            if col in self.df.columns and self.df[col].dtype == 'object':
                # Remove leading/trailing whitespace
                self.df[col] = self.df[col].str.strip()
        
        print("✓ Removed leading/trailing whitespace from text columns")
        cleaning_log.append("Standardized text formatting (removed whitespace)")
        
        # 5. Data Validation
        print("\n--- Data Validation ---")
        
        # Remove records with invalid age (if any)
        invalid_age = self.df[(self.df['Age'] < 0) | (self.df['Age'] > 120)]
        if len(invalid_age) > 0:
            self.df = self.df[(self.df['Age'] >= 0) & (self.df['Age'] <= 120)]
            print(f"✓ Removed {len(invalid_age)} records with invalid age values")
            cleaning_log.append(f"Removed {len(invalid_age)} records with invalid age")
        
        # Remove records with invalid quantity
        invalid_qty = self.df[self.df['Quantity'] <= 0]
        if len(invalid_qty) > 0:
            self.df = self.df[self.df['Quantity'] > 0]
            print(f"✓ Removed {len(invalid_qty)} records with invalid quantity")
            cleaning_log.append(f"Removed {len(invalid_qty)} records with invalid quantity")
        
        # Remove records with invalid unit price
        invalid_price = self.df[self.df['Unit_Price'] <= 0]
        if len(invalid_price) > 0:
            self.df = self.df[self.df['Unit_Price'] > 0]
            print(f"✓ Removed {len(invalid_price)} records with invalid unit price")
            cleaning_log.append(f"Removed {len(invalid_price)} records with invalid unit price")
        
        # Validate Total_Sales calculation
        self.df['Calculated_Total'] = self.df['Quantity'] * self.df['Unit_Price']
        mismatched = np.abs(self.df['Total_Sales'] - self.df['Calculated_Total']) > 0.01
        
        if mismatched.sum() > 0:
            print(f"⚠ Correcting {mismatched.sum()} Total_Sales values")
            self.df.loc[mismatched, 'Total_Sales'] = self.df.loc[mismatched, 'Calculated_Total']
            cleaning_log.append(f"Corrected {mismatched.sum()} Total_Sales calculations")
        
        self.df.drop('Calculated_Total', axis=1, inplace=True)
        
        # Note on outliers
        print("\n--- Outlier Treatment ---")
        print("✓ Outliers preserved: High-value transactions are legitimate business data")
        print("  Outliers in Total_Sales may represent bulk orders or premium products")
        cleaning_log.append("Outliers preserved as legitimate high-value transactions")
        
        final_rows = len(self.df)
        rows_removed = initial_rows - final_rows
        
        print(f"\n--- Cleaning Summary ---")
        print(f"Initial rows: {initial_rows}")
        print(f"Final rows: {final_rows}")
        print(f"Rows removed: {rows_removed} ({rows_removed/initial_rows*100:.2f}%)")
        
        self.cleaning_log = cleaning_log
        return cleaning_log
    
    def engineer_features(self):
        """Create additional useful features from existing data."""
        print("\n" + "=" * 80)
        print("FEATURE ENGINEERING")
        print("=" * 80)
        
        # Extract date components
        if 'Order_Date' in self.df.columns:
            self.df['Order_Year'] = self.df['Order_Date'].dt.year
            self.df['Order_Month'] = self.df['Order_Date'].dt.month
            self.df['Order_Quarter'] = self.df['Order_Date'].dt.quarter
            self.df['Order_Day_of_Week'] = self.df['Order_Date'].dt.day_name()
            print("✓ Created date-based features: Order_Year, Order_Month, Order_Quarter, Order_Day_of_Week")
        
        # Create age groups
        if 'Age' in self.df.columns:
            bins = [0, 18, 30, 45, 60, 120]
            labels = ['Under 18', '18-30', '31-45', '46-60', 'Above 60']
            self.df['Age_Group'] = pd.cut(self.df['Age'], bins=bins, labels=labels, right=True)
            print("✓ Created Age_Group feature")
        
        # Create price category
        if 'Unit_Price' in self.df.columns:
            price_quartiles = self.df['Unit_Price'].quantile([0.25, 0.5, 0.75])
            self.df['Price_Category'] = pd.cut(
                self.df['Unit_Price'],
                bins=[0, price_quartiles[0.25], price_quartiles[0.5], 
                      price_quartiles[0.75], float('inf')],
                labels=['Low', 'Medium', 'High', 'Premium'],
                right=True
            )
            print("✓ Created Price_Category feature")
        
        print(f"\n✓ Total features in dataset: {len(self.df.columns)}")
    
    def validate_cleaned_data(self):
        """Final validation of cleaned dataset."""
        print("\n" + "=" * 80)
        print("FINAL DATA VALIDATION")
        print("=" * 80)
        
        validation_results = {}
        
        # Check for missing values
        missing_count = self.df.isnull().sum().sum()
        validation_results['missing_values'] = missing_count
        print(f"Missing values: {missing_count}")
        
        # Check for duplicates
        duplicate_count = self.df.duplicated().sum()
        validation_results['duplicate_rows'] = duplicate_count
        print(f"Duplicate rows: {duplicate_count}")
        
        # Check data types
        print("\nData types:")
        for col in self.df.columns:
            print(f"  {col}: {self.df[col].dtype}")
        
        # Check value ranges
        print("\nNumerical value ranges:")
        numerical_cols = ['Age', 'Quantity', 'Unit_Price', 'Total_Sales']
        for col in numerical_cols:
            if col in self.df.columns:
                print(f"  {col}: [{self.df[col].min():.2f}, {self.df[col].max():.2f}]")
        
        # Verify Total_Sales calculation
        self.df['Calculated_Total'] = self.df['Quantity'] * self.df['Unit_Price']
        mismatched = np.abs(self.df['Total_Sales'] - self.df['Calculated_Total']) > 0.01
        validation_results['total_sales_mismatches'] = mismatched.sum()
        print(f"\nTotal_Sales calculation mismatches: {mismatched.sum()}")
        self.df.drop('Calculated_Total', axis=1, inplace=True)
        
        print("\n✓ Data validation complete")
        
        return validation_results
    
    def export_cleaned_data(self, output_path='data/processed/cleaned_sales_dataset.csv'):
        """Export the cleaned dataset."""
        print("\n" + "=" * 80)
        print("EXPORTING CLEANED DATASET")
        print("=" * 80)
        
        # Ensure output directory exists
        Path(output_path).parent.mkdir(parents=True, exist_ok=True)
        
        # Export to CSV
        self.df.to_csv(output_path, index=False)
        
        print(f"✓ Cleaned dataset exported to: {output_path}")
        print(f"✓ Total records: {len(self.df)}")
        print(f"✓ Total columns: {len(self.df.columns)}")
        
        return output_path
    
    def generate_reports(self):
        """Generate comprehensive data quality and cleaning reports."""
        print("\n" + "=" * 80)
        print("GENERATING REPORTS")
        print("=" * 80)
        
        # Data Quality Report
        with open('reports/data_quality_report.md', 'w', encoding='utf-8') as f:
            f.write("# Data Quality Assessment Report\n\n")
            f.write("**ApexPlanet Software Pvt. Ltd. - Data Analytics Internship**\n\n")
            f.write("**Task 1: Data Immersion & Wrangling**\n\n")
            f.write(f"**Author:** Vedant Kulkarni\n\n")
            f.write(f"**Date:** December 7, 2026\n\n")
            f.write("---\n\n")
            
            f.write("## 1. Dataset Overview\n\n")
            f.write(f"- **Source File:** ApexPlanet_DataAnalytics_Dataset.xlsx\n")
            f.write(f"- **Sheet Name:** Sales_Dataset\n")
            f.write(f"- **Total Records:** {len(self.df_original)}\n")
            f.write(f"- **Total Columns:** {len(self.df_original.columns)}\n")
            f.write(f"- **Columns:** {', '.join(self.df_original.columns)}\n\n")
            
            f.write("## 2. Data Quality Issues Identified\n\n")
            
            if self.data_quality_issues:
                for issue, details in self.data_quality_issues.items():
                    f.write(f"### {issue.replace('_', ' ').title()}\n\n")
                    if isinstance(details, pd.DataFrame):
                        f.write(details.to_markdown(index=False))
                    else:
                        f.write(f"- **Count:** {details}\n")
                    f.write("\n\n")
            else:
                f.write("No significant data quality issues identified.\n\n")
            
            f.write("## 3. Data Quality Dimensions Assessed\n\n")
            f.write("1. **Completeness:** Missing value analysis\n")
            f.write("2. **Uniqueness:** Duplicate record detection\n")
            f.write("3. **Validity:** Data type and range validation\n")
            f.write("4. **Accuracy:** Business rule validation (e.g., Total_Sales calculation)\n")
            f.write("5. **Consistency:** Text formatting and categorical value consistency\n\n")
            
            f.write("## 4. Visualizations\n\n")
            f.write("See the `visualizations/` folder for:\n\n")
            f.write("- Missing values chart\n")
            f.write("- Numerical distributions\n")
            f.write("- Outlier analysis boxplots\n\n")
        
        print("✓ Data quality report generated: reports/data_quality_report.md")
        
        # Cleaning Summary Report
        with open('reports/cleaning_summary.md', 'w', encoding='utf-8') as f:
            f.write("# Data Cleaning Summary\n\n")
            f.write("**ApexPlanet Software Pvt. Ltd. - Data Analytics Internship**\n\n")
            f.write("**Task 1: Data Immersion & Wrangling**\n\n")
            f.write(f"**Author:** Vedant Kulkarni\n\n")
            f.write(f"**Date:** December 7, 2026\n\n")
            f.write("---\n\n")
            
            f.write("## Cleaning Operations Performed\n\n")
            
            if hasattr(self, 'cleaning_log') and self.cleaning_log:
                for idx, operation in enumerate(self.cleaning_log, 1):
                    f.write(f"{idx}. {operation}\n")
            
            f.write("\n## Before vs After Comparison\n\n")
            f.write("| Metric | Before | After | Change |\n")
            f.write("|--------|--------|-------|--------|\n")
            f.write(f"| Total Records | {len(self.df_original)} | {len(self.df)} | {len(self.df) - len(self.df_original)} |\n")
            f.write(f"| Total Columns | {len(self.df_original.columns)} | {len(self.df.columns)} | {len(self.df.columns) - len(self.df_original.columns)} |\n")
            
            original_missing = self.df_original.isnull().sum().sum()
            final_missing = self.df.isnull().sum().sum()
            f.write(f"| Missing Values | {original_missing} | {final_missing} | {final_missing - original_missing} |\n")
            
            original_duplicates = self.df_original.duplicated().sum()
            final_duplicates = self.df.duplicated().sum()
            f.write(f"| Duplicate Rows | {original_duplicates} | {final_duplicates} | {final_duplicates - original_duplicates} |\n\n")
            
            f.write("## Data Quality Improvement\n\n")
            f.write(f"- **Completeness:** {((1 - final_missing/len(self.df)/len(self.df.columns))*100):.2f}%\n")
            f.write(f"- **Uniqueness:** {((1 - final_duplicates/len(self.df))*100):.2f}%\n")
            f.write("- **Validity:** All records passed validation checks\n")
            f.write("- **Consistency:** Text formatting standardized across all categorical columns\n\n")
            
            f.write("## Final Dataset Specifications\n\n")
            f.write(f"- **File Name:** cleaned_sales_dataset.csv\n")
            f.write(f"- **Location:** data/processed/\n")
            f.write(f"- **Records:** {len(self.df)}\n")
            f.write(f"- **Columns:** {len(self.df.columns)}\n")
            f.write(f"- **File Size:** ~{len(self.df) * len(self.df.columns) * 10 / 1024:.2f} KB (estimated)\n\n")
        
        print("✓ Cleaning summary generated: reports/cleaning_summary.md")


def main():
    """Main execution function."""
    print("\n" + "=" * 80)
    print("APEXPLANET DATA ANALYTICS INTERNSHIP")
    print("TASK 1: DATA IMMERSION & WRANGLING")
    print("=" * 80)
    print("\nAuthor: Vedant Kulkarni")
    print("Organization: ApexPlanet Software Pvt. Ltd.")
    print("Date: December 2026\n")
    
    # Initialize data wrangler
    file_path = 'data/raw/ApexPlanet_DataAnalytics_Dataset.xlsx'
    wrangler = DataWrangler(file_path)
    
    # Execute data wrangling pipeline
    if not wrangler.load_data():
        print("\n✗ Failed to load dataset. Please check the file path and try again.")
        return
    
    # Phase 1: Data Access & Familiarization
    wrangler.inspect_data()
    wrangler.create_data_dictionary()
    
    # Phase 2: Data Quality Assessment
    wrangler.assess_data_quality()
    wrangler.visualize_data_quality()
    
    # Phase 3: Data Cleaning & Transformation
    wrangler.clean_data()
    wrangler.engineer_features()
    wrangler.validate_cleaned_data()
    
    # Export and Report
    wrangler.export_cleaned_data()
    wrangler.generate_reports()
    
    print("\n" + "=" * 80)
    print("DATA WRANGLING PROCESS COMPLETED SUCCESSFULLY!")
    print("=" * 80)
    print("\n✓ All deliverables generated:")
    print("  - Data Dictionary: reports/data_dictionary.xlsx")
    print("  - Data Quality Report: reports/data_quality_report.md")
    print("  - Cleaning Summary: reports/cleaning_summary.md")
    print("  - Cleaned Dataset: data/processed/cleaned_sales_dataset.csv")
    print("  - Visualizations: visualizations/")
    print("\n✓ Ready for GitHub submission!\n")


if __name__ == "__main__":
    main()
