import os
import shutil
from rpi_max30102 import logging


class DataDownloader:
    def __init__(self):
        self.source_path = r'/Users/maxqanie/Library/CloudStorage/OneDrive-Personal/onedrive_sync'
        self.destination_path_reports = r'/Users/maxqanwie/PycharmProjects/rpi-max30102-gitlab/ppg_database/reports'
        self.destination_path_samples = r'/Users/maxqanie/PycharmProjects/rpi-max30102-gitlab/ppg_database/raw_samples'
        self.destination_path_masimo = r'/Users/maxqanie/PycharmProjects/rpi-max30102-gitlab/ppg_database/Masimo'

        self.setup_logging()

    def setup_logging(self):
        logging.basicConfig(filename='app.log', level=logging.DEBUG, format='%(asctime)s - %(levelname)s - %(message)s')

    def check_directories(self):
        directories = [self.source_path, self.destination_path_reports, self.destination_path_samples,
                       self.destination_path_masimo]
        for directory in directories:
            if os.path.isdir(directory):
                print(f"The directory '{directory}' exists.")
            else:
                print(f"The directory '{directory}' does not exist.")

    def find_samples_files(self):
        return [f for f in os.listdir(self.source_path) if f.endswith('.csv') and '-samples-' in f]

    def find_reports_files(self):
        return [f for f in os.listdir(self.source_path) if f.endswith('.csv') and '-reports-' in f]

    def find_masimo_files(self):
        return [f for f in os.listdir(self.source_path) if f.endswith('.csv') and '_Masimo_' in f]

    def secure_copy_files(self, source_files, destination_path):
        try:
            for file in source_files:
                shutil.copyfile(os.path.join(self.source_path, file), os.path.join(destination_path, file))
                print(f"Copied file '{file}' from '{self.source_path}' to '{destination_path}'")
        except PermissionError as e:
            print(f"PermissionError: {e}. Please check the folder permissions and ensure you have access.")
        except FileNotFoundError as e:
            print(f"FileNotFoundError: {e}. The source or destination directory may not exist.")
        except Exception as e:
            print(f"An unexpected error occurred: {e}")
        else:
            print(f"Files copied successfully from {self.source_path} to {destination_path}.")

    def download_data(self):
        self.check_directories()

        files_names_samples = self.find_samples_files()
        files_names_reports = self.find_reports_files()
        files_names_masimo = self.find_masimo_files()

        # print(f"Copying samples files from {self.source_path} to {self.destination_path_samples}")
        # self.secure_copy_files(files_names_samples, self.destination_path_samples)

        # print(f"Copying reports files from {self.source_path} to {self.destination_path_reports}")
        # self.secure_copy_files(files_names_reports, self.destination_path_reports)

        print(f"Copying reports files from {self.source_path} to {self.destination_path_masimo}")
        self.secure_copy_files(files_names_masimo, self.destination_path_masimo)


if __name__ == '__main__':
    downloader = DataDownloader()
    downloader.download_data()
