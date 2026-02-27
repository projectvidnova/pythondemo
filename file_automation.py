"""
File Automation Script - Real-World Demo
Demonstrates how to organize messy files automatically using Python
Perfect for Engineering Foundation students to understand automation

Author: AI Demo
Date: 2026
"""

import os
import shutil
from pathlib import Path
from datetime import datetime

# ============================================================================
# STEP 1: Define File Categories and Their Extensions
# ============================================================================

# Dictionary mapping file types to their extensions
FILE_CATEGORIES = {
    'PDFs': ['.pdf'],
    'Images': ['.jpg', '.jpeg', '.png', '.gif', '.bmp', '.svg', '.webp'],
    'CSVs': ['.csv', '.xlsx', '.xls'],
    'Documents': ['.doc', '.docx', '.txt', '.pptx'],
    'Videos': ['.mp4', '.avi', '.mov', '.mkv', '.flv'],
    'Audio': ['.mp3', '.wav', '.flac', '.m4a'],
}

# ============================================================================
# STEP 2: Function to Get File Extension
# ============================================================================

def get_file_extension(filename):
    """
    Extract the file extension from a filename
    
    Args:
        filename (str): Name of the file
    
    Returns:
        str: File extension in lowercase (e.g., '.pdf', '.jpg')
    """
    # Use os.path.splitext to separate name from extension
    _, extension = os.path.splitext(filename)
    return extension.lower()


# ============================================================================
# STEP 3: Function to Determine File Category
# ============================================================================

def get_file_category(filename):
    """
    Determine which category a file belongs to based on its extension
    
    Args:
        filename (str): Name of the file
    
    Returns:
        str: Category name, or 'Others' if not in any category
    """
    # Get the file extension
    extension = get_file_extension(filename)
    
    # Loop through each category to find a match
    for category, extensions in FILE_CATEGORIES.items():
        if extension in extensions:
            return category
    
    # If no match found, return 'Others'
    return 'Others'


# ============================================================================
# STEP 4: Function to Create Organized Folders
# ============================================================================

def create_category_folders(target_directory):
    """
    Create folders for each file category in the target directory
    
    Args:
        target_directory (str): Path where folders will be created
    
    Returns:
        dict: Dictionary with category names and their created paths
    """
    created_folders = {}
    
    # Loop through each category
    for category in FILE_CATEGORIES.keys():
        # Create the folder path
        folder_path = os.path.join(target_directory, category)
        
        # Check if folder already exists
        if not os.path.exists(folder_path):
            # Create the folder if it doesn't exist
            os.makedirs(folder_path)
            print(f"✓ Created folder: {category}")
        else:
            print(f"→ Folder already exists: {category}")
        
        # Store the folder path in our dictionary
        created_folders[category] = folder_path
    
    # Also create 'Others' folder for unclassified files
    others_folder = os.path.join(target_directory, 'Others')
    if not os.path.exists(others_folder):
        os.makedirs(others_folder)
        print(f"✓ Created folder: Others")
    
    created_folders['Others'] = others_folder
    return created_folders


# ============================================================================
# STEP 5: Function to Scan and Move Files
# ============================================================================

def organize_files(source_directory, log_data):
    """
    Scan directory for files and move them to their category folders
    
    Args:
        source_directory (str): Directory to scan
        log_data (dict): Dictionary to track statistics
    
    Returns:
        None
    """
    # Get list of all items in the directory
    items = os.listdir(source_directory)
    
    # Loop through each item
    for item in items:
        # Get full path of the item
        item_path = os.path.join(source_directory, item)
        
        # Check if it's a file (not a directory)
        if os.path.isfile(item_path):
            # Determine the category for this file
            category = get_file_category(item)
            
            # Get the destination folder path
            destination_folder = os.path.join(source_directory, category)
            destination_path = os.path.join(destination_folder, item)
            
            # Move the file to its category folder
            try:
                shutil.move(item_path, destination_path)
                print(f"  → Moved: {item} → {category}/")
                
                # Update statistics
                log_data['total_files_moved'] += 1
                
                # Track count by category
                if category not in log_data['files_by_category']:
                    log_data['files_by_category'][category] = 0
                log_data['files_by_category'][category] += 1
                
            except Exception as error:
                # Handle any errors during file movement
                print(f"  ✗ Error moving {item}: {error}")
                log_data['errors'].append(f"{item}: {str(error)}")


# ============================================================================
# STEP 6: Function to Generate Report/Log File
# ============================================================================

def generate_automation_report(source_directory, log_data):
    """
    Create a detailed report of all files moved
    
    Args:
        source_directory (str): Directory where report will be saved
        log_data (dict): Statistics from the automation process
    
    Returns:
        None
    """
    # Define the report file path
    report_path = os.path.join(source_directory, 'automation_report.txt')
    
    # Open the file in write mode
    with open(report_path, 'w') as report_file:
        # Write header
        report_file.write("=" * 70 + "\n")
        report_file.write("FILE AUTOMATION REPORT\n")
        report_file.write("=" * 70 + "\n\n")
        
        # Write timestamp
        report_file.write(f"Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
        report_file.write(f"Directory: {source_directory}\n\n")
        
        # Write summary statistics
        report_file.write("SUMMARY\n")
        report_file.write("-" * 70 + "\n")
        report_file.write(f"Total Files Moved: {log_data['total_files_moved']}\n\n")
        
        # Write breakdown by category
        report_file.write("FILES BY CATEGORY\n")
        report_file.write("-" * 70 + "\n")
        
        for category in sorted(log_data['files_by_category'].keys()):
            count = log_data['files_by_category'][category]
            report_file.write(f"  • {category}: {count} files\n")
        
        # Write errors if any
        if log_data['errors']:
            report_file.write("\n" + "=" * 70 + "\n")
            report_file.write("ERRORS ENCOUNTERED\n")
            report_file.write("-" * 70 + "\n")
            for error in log_data['errors']:
                report_file.write(f"  • {error}\n")
        
        # Write footer
        report_file.write("\n" + "=" * 70 + "\n")
        report_file.write("Automation completed successfully!\n")
        report_file.write("=" * 70 + "\n")
    
    # Print confirmation
    print(f"\n✓ Report generated: automation_report.txt")


# ============================================================================
# STEP 7: Main Function - Orchestrates the Entire Process
# ============================================================================

def main():
    """
    Main function that orchestrates the entire file automation process
    
    This is the entry point of our script
    """
    
    # Print welcome message
    print("\n" + "=" * 70)
    print("FILE AUTOMATION SYSTEM - Organizing Your Messy Files")
    print("=" * 70 + "\n")
    
    # Define the directory to organize (current directory)
    # You can change this to any directory path
    target_directory = os.getcwd()
    
    print(f"Scanning directory: {target_directory}\n")
    
    # Initialize log data to track statistics
    log_data = {
        'total_files_moved': 0,
        'files_by_category': {},
        'errors': []
    }
    
    # STEP 1: Create organized folders
    print("Step 1: Creating category folders...")
    print("-" * 70)
    create_category_folders(target_directory)
    
    # STEP 2: Organize files into their categories
    print("\nStep 2: Organizing files...")
    print("-" * 70)
    organize_files(target_directory, log_data)
    
    # STEP 3: Generate report
    print("\nStep 3: Generating report...")
    print("-" * 70)
    generate_automation_report(target_directory, log_data)
    
    # Print final summary
    print("\n" + "=" * 70)
    print("AUTOMATION COMPLETE!")
    print("=" * 70)
    print(f"Total files moved: {log_data['total_files_moved']}")
    print("Check 'automation_report.txt' for detailed information.\n")


# ============================================================================
# STEP 8: Run the Script
# ============================================================================

if __name__ == "__main__":
    # This ensures main() only runs when script is executed directly
    # (not when imported as a module)
    main()
