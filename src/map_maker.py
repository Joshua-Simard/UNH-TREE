#!/usr/bin/env python

import matplotlib.pyplot as plt
import pandas as pd
import geopandas as gpd
import numpy as np
from shapely.geometry import box, Point
from scipy.ndimage import gaussian_filter

from src.database import DatabaseManager


class MapFactory:
    """
     Creates heatmaps using input data.
     """

    def __init__(self, dbm):
        self.df = pd.DataFrame
        self.dbm = dbm
        # Coordinate System designations
        self.CRS_LAT_LON = "EPSG:4326"  # WGS 84 geographic CRS (lat/lon)
        self.CRS_ALBERS_EQUAL_AREA = "EPSG:5070"  # Projected CRS (in meters)

        # Loading background map
        self.STATES_DATA_URL = ("https://www2.census.gov/geo/tiger/TIGER2020/STATE/"
                                "tl_2020_us_state.zip")
        self.EXCLUDED_STATES_ABBR = ['AL', 'AK', 'AZ', 'AR', 'CA', 'CO', 'DE', 'FL', 'GA', 'HI',
                                     'ID', 'IL', 'IN', 'IA', 'KS', 'KY', 'LA', 'MD', 'MI', 'MN',
                                     'MS', 'MO', 'MT', 'NE', 'NV', 'NJ', 'NM', 'NY', 'NC', 'ND',
                                     'OH', 'OK', 'OR', 'PA', 'SC', 'SD', 'TN', 'TX', 'UT', 'VA',
                                     'WA', 'WV', 'WI', 'WY']

        # Define bounds of background map
        self.CONUS_BOUNDS_MIN_X = 1600000
        self.CONUS_BOUNDS_MIN_Y = 2200000
        self.CONUS_BOUNDS_MAX_X = 2500000
        self.CONUS_BOUNDS_MAX_Y = 3050000

        self.HEATMAP_GRID_SIZE = 10000  #

        self.bounds_gdf = None
        self.sigma = 2

    def set_sigma(self, s):
        self.sigma = int(s)

    def set_resolution(self, r):
        self.HEATMAP_GRID_SIZE = int(r)

    # The idea here is, we take two arguments: First one is mean/med/mode etc. Second is gonna be which column we want to look at.
    def get_data(self, arg):
        args = arg.split()
        if args[0] == "mean":
            pass

    def define_bounds(self, lat, lon, radius_km, grid_size=30):
        """
          Define a circular bounds around a center point.

          Args:
              lat: Center latitude
              lon: Center longitude
              radius_km: Radius in kilometers
          """
        # Create a point in lat/lon CRS
        center_point = Point(lon, lat)
        center_gdf = gpd.GeoDataFrame(geometry=[center_point], crs=self.CRS_LAT_LON)

        # Convert to projected CRS (meters) to work with radius
        center_projected = center_gdf.to_crs(self.CRS_ALBERS_EQUAL_AREA)
        radius_km = int(radius_km)
        radius_meters = int(radius_km * 1000)
        buffered = center_projected.buffer(radius_meters)
        self.bounds_gdf = gpd.GeoDataFrame(geometry=buffered, crs=self.CRS_ALBERS_EQUAL_AREA)

        print(f"Bounds defined: center ({lat}, {lon}), radius {radius_km}km")
        return self.bounds_gdf

    def gen_heatmap(self, frames, dependent):
        """
          Generate a heatmap.

          Args:
              frames: Selected frames
              dependent: Selected dependent variable
          """
        self.df = self.dbm.get_combined_df(frames)

        # Convert long/lat into pixel geometry on map
        geometry = gpd.points_from_xy(self.df['longitude'], self.df['latitude'], crs=self.CRS_LAT_LON)
        gdf = gpd.GeoDataFrame(self.df, geometry=geometry).to_crs(self.CRS_ALBERS_EQUAL_AREA)

        states_gdf = gpd.read_file(self.STATES_DATA_URL)
        states_gdf = states_gdf[~states_gdf['STUSPS'].isin(self.EXCLUDED_STATES_ABBR)].copy()
        states_gdf = states_gdf.to_crs(self.CRS_ALBERS_EQUAL_AREA)

        # Clip background map/data to be within bounds
        if self.bounds_gdf is not None:
            # Use custom circular bounds
            bounds_box = self.bounds_gdf.geometry.iloc[0]
        else:
            # Use default CONUS bounds
            bounds_box = box(self.CONUS_BOUNDS_MIN_X, self.CONUS_BOUNDS_MIN_Y,
                             self.CONUS_BOUNDS_MAX_X, self.CONUS_BOUNDS_MAX_Y)

        clipped_states = gpd.clip(states_gdf, bounds_box)

        # Calculate grid bounds
        if self.bounds_gdf is not None:
            bounds = self.bounds_gdf.geometry.iloc[0].bounds
            min_x, min_y, max_x, max_y = bounds
        else:
            min_x = self.CONUS_BOUNDS_MIN_X
            max_x = self.CONUS_BOUNDS_MAX_X
            min_y = self.CONUS_BOUNDS_MIN_Y
            max_y = self.CONUS_BOUNDS_MAX_Y

        x_bins = np.arange(min_x, max_x + self.HEATMAP_GRID_SIZE, self.HEATMAP_GRID_SIZE)
        y_bins = np.arange(min_y, max_y + self.HEATMAP_GRID_SIZE, self.HEATMAP_GRID_SIZE)

        test = self.df[dependent]

        heatmap, x_edges, y_edges = np.histogram2d(gdf.geometry.x,
                                                   gdf.geometry.y,
                                                   bins=[x_bins, y_bins],
                                                   density=False,
                                                   weights=test)
        heatmap = gaussian_filter(heatmap, self.sigma)

        cmap = plt.cm.hot
        norm = None

        fig, ax = plt.subplots(figsize=(15, 12))
        clipped_states.plot(ax=ax, color='none', edgecolor='white', linewidth=1)
        vmax = np.max(heatmap)
        img = ax.imshow(heatmap.T,
                        extent=[x_edges[0], x_edges[-1],
                                y_edges[0], y_edges[-1]],
                        origin='lower', cmap=cmap,
                        norm=norm, alpha=1.0,
                        vmin=0, vmax=vmax)

        # Labeling
        ax.set_title('GHG', fontsize=22)
        ax.set_xlabel('')
        ax.set_ylabel('')
        ax.axis('off')

        ticks = np.linspace(0, vmax, 6, dtype=int)
        cbar = plt.colorbar(img, ax=ax, shrink=0.6, ticks=ticks)
        cbar.set_label('\nProducers Per Cell', fontsize=15)
        cbar.ax.set_yticklabels(list(map(str, ticks)))

        plt.show()