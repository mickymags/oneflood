from pathlib import Path 
from datetime import date
import numpy as np 

class flood_map(): 
    """ Base Class for Flood Map products (e.g. DSWx-HLS, DSWx-S1)"""

    def __init__(self, fm_path : Path): 
        self.filepath = Path(fm_path)

        local_path = str(self.filepath).split('/')[-1]

        print(f'filename being evaluated: {local_path}')

        ################### Identify the product, tag it as a product attribute #################
        #if local_path.startswith('OPERA_L3_DSWx-S1'):
        if 'DSWx-S1' in local_path:
            self.product = 'DSWx_S1'
            print('s1')
        # elif'local_path.startswith('OPERA_L3_DSWx-HLS'):
        elif 'DSWx-HLS' in local_path:
            self.product = 'DSWx_HLS'
            print('HLS')
        elif local_path.startswith('VIIRS-Flood-1day-GLB'):
            self.product = 'VFM_1day_GLB'
            print('VIIRS')

        ### TODO need to add GFM and MCDWD product here ###
        else: 
            print(f'{local_path} is not accepted as a sufficient product')

        ############## Identify the Product Layer ########################
        if self.product == 'DSWx_S1':
            if 'B01_WTR' in local_path:
                self.layer = 'water'
            if 'B02_BWTR' in local_path: 
                self.layer = 'binary_water'

        if self.product == 'DSWx_HLS':
            if 'B01_WTR' in local_path:
                self.layer = 'water'
            if 'B02_BWTR' in local_path:
                self.layer = 'binary_water'
                
        #TODO add GFM, VFM, and MCDWD 

        ############# Assign Other Attributes ############
        # If the product is DSWx-S1, assign the spatial extent, spatial resolution, temporal extent, temporal resolution, and projection
        if self.product == 'DSWx_S1': 
            self.spatial_extent = 'Near-Global (all landmasses excluding Antarctica)'
            self.spatial_resolution = 30                                                   # Spatial Resolution in Meters as an int
            self.temporal_extent_start = date.fromisoformat('2024-08-21')                  # Temporal Extent Start date as a datetime.date object
            self.temporal_extent_end = date.today()                                        # Temporal Extent End date as a datetime.date object 
            self.temporal_resolution = np.float32(6)                                       # Average Revisit Time in Days as a float

        elif self.product == 'DSWx_HLS':
            self.spatial_extent = 'Near-Global (all landmasses excluding Antarctica)'
            self.spatial_resolution = 30                                                   # Spatial Resolution in Meters as an int
            self.temporal_extent_start = date.fromisoformat('2023-04-01')                  # Temporal Extent Start date as a datetime.date object 
            self.temporal_extent_end = date.today()                                        # Temporal Extent End date as a datetime.date object 
            self.temporal_resolution = np.float32(2.9)                                     # Average revisit time in days as a float (according to Li and Roy 2017)

        ### TODO need to add VFM, GFM, and MCDWD

        else:
            print(f'{self.product} is not recognized as a product.')