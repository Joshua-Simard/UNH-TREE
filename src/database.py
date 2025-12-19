#!/usr/bin/env python

from typing import Optional
import pandas as pd
import urllib.request
import os
import json

class DatabaseManager:
    """
    Manages a collection of Database objects, including adding, removing,
    caching, loading, and combining datasets.
    """
    def __init__(self, home_dir: str = "."):
        """
        Initialize a DatabaseManager.

        Args:
            home_dir (str): Base directory for storing database metadata and cache.
        """
        self.databases: dict[str, Database] = dict()

        self.home_dir = home_dir

    def _url_gets_csv(self, url: str) -> bool:
        """
        Check whether a URL points to a CSV resource.

        Args:
            url (str): The URL to test.

        Returns:
            bool: True if the URL responds with a CSV content type, False otherwise.
        """
        try:
            with urllib.request.urlopen(url) as response:
                content_type = response.headers.get("Content-Type", "")
                return "text/csv" in content_type.lower()
        except ValueError:
            return False


    def add(self, name, url):
        """
        Add a new database by name and URL if it does not already exist
        and the URL points to a CSV file.

        Args:
            name (str): Name of the database.
            url (str): URL pointing to the CSV dataset.

        Returns:
            bool: True if the database was successfully added, False otherwise.
        """
        if self.get(name) is None and self._url_gets_csv(url):
            new_database = Database(name, url, home_dir=self.home_dir)
            if new_database.save():
                new_database.cache()
                self.databases[name] = new_database
                return True
        return False

    def remove(self, name):
        """
        Remove a database from the manager and delete its saved metadata
        and cached data.

        Args:
            name (str): Name of the database to remove.

        Returns:
            bool: True if removal succeeded, False otherwise.
        """
        if self.get(name) is not None:
            rem = self.databases.pop(name)
            rem.unsave()
            rem.uncache()
            return True
        return False

    def cache(self, name: Optional[str] = None):
        """
        Cache one database or all databases.

        Args:
            name (Optional[str]): Name of the database to cache.
                                  If None, caches all databases.

        Returns:
            bool: True if caching succeeded, False otherwise.
        """
        if name is None:
            for _, db in self.databases.items():
                db.cache()
            return True

        if self.get(name) is not None:
            self.get(name).cache()
            return True
        return False

    def uncache(self, name: Optional[str] = None):
        """
        Remove cached CSV files for one database or all databases.

        Args:
            name (Optional[str]): Name of the database to uncache.
                                  If None, uncaches all databases.

        Returns:
            bool: True if uncaching succeeded, False otherwise.
        """
        if name is None:
            for _, db in self.databases.items():
                db.uncache()
            return True

        if self.get(name) is not None:
            self.get(name).uncache()
            return True
        return False

    def load(self):
        """
        Load all saved databases from disk into memory.

        Expects JSON metadata files in the `data/databases` directory.
        """
        db_dir = f"{self.home_dir}/data/databases"
        if not os.path.exists(db_dir):
            print("Couldn't find DB path...")
            return

        for path in os.listdir(db_dir):
            if path.endswith(".json"):
                with open(f"{db_dir}/{path}", "r") as f:
                    data_dict = json.load(f)

                self.databases[data_dict["db_name"]] = Database.load(data_dict["db_name"], self.home_dir)

    def get(self, name):
        """
        Retrieve a database by name.

        Args:
            name (str): Database name.

        Returns:
            Database | None: The database if found, otherwise None.
        """
        return self.databases.get(name)

    def get_combined_df(self, names):
        """
        Combine multiple database CSVs into a single DataFrame.

        Args:
            names (list[str]): List of database names.

        Returns:
            pd.DataFrame: Combined DataFrame.
        """
        df1 = pd.DataFrame()
        df2 = pd.DataFrame()
        for name in names:
            df1 = self.get_data_frame(name)
            frames = [df1, df2]
            df2 = pd.concat(frames)

        return df2

    def get_data_frame(self, name):
        """
        Retrieve a cached database as a Pandas DataFrame.

        Args:
            name (str): Database name.

        Returns:
            pd.DataFrame: Data from the database.
        """
        return self.get(name).get_data_frame()

    def items(self):
        """
        Return all managed database items.

        Returns:
            dict_items: Key-value pairs of database names and objects.
        """
        return self.databases.items()

    def __iter__(self):
        """
        Iterate over stored databases.

        Returns:
            iterator: Iterator over database items.
        """
        return iter(self.databases.items())

class Database:
    """
    Represents a single CSV-backed database with persistent metadata
    and a local cached file.
    """
    def __init__(self, name: str, url: str, home_dir: Optional[str] = "."):
        """
        Initialize a Database object.

        Args:
            name (str): Database name.
            url (str): CSV source URL.
            home_dir (Optional[str]): Base directory for storage.
        """
        self.name = name.lower()
        self.url = url

        self.db_dir = f"{home_dir}/data/databases"
        self.cache_dir = f"{home_dir}/data/cache"

        self.db_path = f"{home_dir}/data/databases/{name}.json"
        self.cache_path = f"{home_dir}/data/cache/{name}.csv"

    # cache folder with csv files, update periodically and read and stuff
    def cache(self):
        """
        Download and cache the CSV dataset locally.

        Returns:
            bool: Always True if successful.
        """
        os.makedirs(self.cache_dir, exist_ok=True)
        self.cache_path = f"{self.cache_dir}/{self.name}.csv"
        urllib.request.urlretrieve(self.url, self.cache_path)
        return True

    # delete cached folder
    def uncache(self):
        """
        Delete the cached CSV file.

        Returns:
            bool: True if deleted, False if the file did not exist.
        """
        if os.path.exists(self.cache_path):
            os.remove(self.cache_path)
            return True
        return False

    def get_url(self):
        """
        Get the source URL of the database.

        Returns:
            str: Database URL.
        """
        return self.url

    def get_name(self):
        """
        Get the database name.

        Returns:
            str: Database name.
        """
        return self.name

    # Save database object using name as unique id and cache on save
    def save(self):
        """
        Save database metadata to disk as JSON.

        Returns:
            bool: False if the database already exists, True otherwise.
        """
        os.makedirs(self.db_dir, exist_ok=True)

        data_dict = {
            "db_name": self.name,
            "db_url": self.url,
        }
        print(f"Saving at: {self.db_path}")
        with open(self.db_path, "w") as f:
            json.dump(data_dict, f)

        return True

    # Remove save
    def unsave(self):
        """
        Delete the saved database metadata from disk.

        Returns:
            bool: True if deleted, False if it did not exist.
        """
        if os.path.exists(self.db_path):
            os.remove(self.db_path)
            return True
        return False


    # Return False if new path exists, else return True. Move save if it exists else just rename object
    def rename(self, name):
        """
        Rename the database and update file paths if saved.

        Args:
            name (str): New database name.

        Returns:
            bool: False if the new name already exists, True otherwise.
        """
        new_path = f"{self.db_dir}/{name}.json"

        if os.path.exists(new_path):
            return False

        self.name = name
        if not os.path.exists(self.db_path): # old path doesn't exist and new path also doesn't so just rename object
            return True

        # old path exists and new path doesn't so move files
        self.db_path = new_path
        os.rename(self.db_path, new_path)
        if os.path.exists(self.cache_path):
            new_cache_path = f"{self.cache_dir}/{self.name}.csv"
            os.rename(self.cache_path, new_cache_path)
        return True

    @staticmethod
    def load(name, home_dir: str = ".."):
        """
        Load a Database object from its saved JSON metadata.

        Args:
            name (str): Database name.
            home_dir (str): Base directory for storage.

        Returns:
            Database | None: Loaded database object if found.
        """
        db_path = f"{home_dir}/data/databases/{name}.json"

        if os.path.exists(db_path):
            with open(db_path, "r") as f:
                data_dict = json.load(f)
            return Database(data_dict["db_name"], data_dict["db_url"], home_dir)

        return None


    # Return data as DataFrame
    def get_data_frame(self):
        """
        Load the cached CSV file into a Pandas DataFrame.

        Returns:
            pd.DataFrame: Cached dataset or an empty DataFrame if not cached.
        """
        frame = pd.DataFrame
        if os.path.exists(self.cache_path):
            frame = pd.read_csv(self.cache_path)
        return frame

    def __str__(self):
        """
        Return the contents of the cached CSV as a string.

        Returns:
            str: File contents or error message if not found.
        """
        try:
            with open(self.cache_path, "r") as f:
                return f.read().__str__()
        except FileNotFoundError:
            return "FILE NOT FOUND"
