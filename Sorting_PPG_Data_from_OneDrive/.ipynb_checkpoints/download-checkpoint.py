import os
import shutil
from rpi_max30102 import logging


def main():
    logging.basicConfig(filename='app.log', level=logging.DEBUG, format='%(asctime)s - %(levelname)s - %(message)s')
    source_path = r'/Users/maxqanie/Library/CloudStorage/OneDrive-Personal/onedrive_sync'
    destination_path_reports = r'/Users/maxqanie/PycharmProjects/rpi-max30102-gitlab/ppg_database/reports'
    destination_path_samples = r'/Users/maxqanie/PycharmProjects/rpi-max30102-gitlab/ppg_database/raw_samples'

    if os.path.isdir(source_path):
        print("The directory exists")
    else:
        print("The directory does not exist")

    if os.path.isdir(destination_path_reports):
        print("The directory exists")
    else:
        print("The directory does not exist")

    if os.path.isdir( destination_path_samples):
        print("The directory exists")
    else:
        print("The directory does not exist")

    files_names_samples = finder_samples(source_path)
    files_names_reports = finder_reports(source_path)
    print(files_names_reports)
    print(files_names_samples)
    print(f"Copying samples files from {source_path} to {destination_path_samples}")
    print(f"Copying reports files from {source_path} to {destination_path_reports}")
    secure_copy_file(source_path, destination_path_samples, files_names_samples)
    secure_copy_file(source_path, destination_path_reports, files_names_reports)


def finder_samples(folder_path):
    return [f for f in os.listdir(folder_path) if f.endswith('.csv') and '-samples-' in f]


def finder_reports(source_path):
    return [f for f in os.listdir(source_path) if f.endswith('.csv') and '-reports-' in f]


def secure_copy_file(source_path, destination_path, reports_files_names):
    try:
        for file in reports_files_names:
            shutil.copyfile(os.path.join(source_path, file), os.path.join(destination_path, file))
            print(f"Copied file '{file}' from '{source_path}' to '{destination_path}'")
    except PermissionError as e:
        print(f"PermissionError: {e}. Please check the folder permissions and ensure you have access.")
    except FileNotFoundError as e:
        print(f"FileNotFoundError: {e}. The source or destination directory may not exist.")
    except Exception as e:
        print(f"An unexpected error occurred: {e}")
    else:
        print(f"Files copied successfully from {source_path} to {destination_path}.")


if __name__ == '__main__':
    main()



