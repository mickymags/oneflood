# This script serves to transform each Level-3 Flood product to a binary 
# schema where 0 represents nonwater and 1 represents water, and have values 
# of 2 for insufficient data
from pathlib import Path
from flood_maps import flood_map
from osgeo import gdal

gdal.UseExceptions()

def vfm_binarize(fm: flood_map) -> flood_map: 
    """
    This function is designed to binarize the VFM_1day_GLB product
    """
    assert fm.product == 'VFM_1day_GLB', 'Only VFM can be used for the vfm_binarize function.'

    fm_filepath = fm.filepath
    parent_dir = fm_filepath.parent 
    binary_vfm = parent_dir / 'vfm_binary.tif'

    vfm_open = gdal.Open(fm_filepath)
    vfm_band = vfm_open.GetRasterBand(1)
    vfm_data = vfm_band.ReadAsArray()

    ############# Set Nonwater Pixels to 0 ############
    # Pixel Values of 16 indicate clear-sky bare land 
    vfm_data[vfm_data == 16] = 0 

    # Pixel Values of 17 indicate clear-sky vegetation
    vfm_data[vfm_data == 17] = 0 

    # Pixel values of 20 indicate snow cover 
    vfm_data[vfm_data == 20] = 0 

    # Pixel values of 25 indicate ice 
    vfm_data[vfm_data == 25] = 0

    # Pixel Values of 27 indicate river/lake covered in ice 
    vfm_data[vfm_data == 27] = 0

    # Pixel Values of 38 indicate supra-snow ice water, mix
    vfm_data[vfm_data == 38] = 0 
    # NOTE that these are intentionally set to be nonwater.

    # Pixel Values between 100 and 150 indicate the relative percentage of a flooded pixel 
    # that has been identified to be water. 101 corresponds to 1% flooded, 150 corresponds to 
    # 50% flooded. We intentionally set 0-50% flooded pixels as non-flooded.
    vfm_data[(vfm_data > 100) & (vfm_data < 150)] = 0


    # We put these out of order so that we dont overwrite the water as 1. 
    ############# Set Masked Pixels to 2   ############
    # Pixel values of 1 inidcate bad data pixels 
    vfm_data[vfm_data == 1] = 2 

    # Pixel values of 30 indicate pixels where there is cloud cover 
    vfm_data[vfm_data == 30] = 2 

    # Pixel values of 50 indicate pixels that have shadows from clouds or terrains 
    vfm_data[vfm_data == 50] = 2

    ############# Set Water Pixels to 1    ############
    # Pixel values of 15 indicate open water without water fraction retrieval 
    vfm_data[vfm_data == 15] = 1 

    # Pixel values of 99 indicate open normal water from a river, lake, reservation, ocean, etc. 
    vfm_data[vfm_data == 99] = 1 

    # Pixel values greater than 150 indicate a pixel is 50% flooded or more 
    vfm_data[vfm_data >= 150] = 1



    ########### Create Output Raster #############
    driver = gdal.GetDriverByName('GTiff')          # Get the GTiff Driver 
    out_ds = driver.Create(
        binary_vfm,                                 
        vfm_open.RasterXSize,
        vfm_open.RasterYSize,
        1,
        gdal.GDT_Byte
    )

    ########### Copy Spatial Metadata ###########
    out_ds.SetGeoTransform(vfm_open.GetGeoTransform())
    out_ds.SetProjection(vfm_open.GetProjection())

    ########## Write Modified Array  #############
    out_band = out_ds.GetRasterBand(1)
    out_band.SetNoDataValue(2)
    out_band.WriteArray(vfm_data)

    ########## Clean Up ###########################
    out_band.FlushCache()
    out_band = None 
    vfm_band = None 
    vfm_open = None 
    out_ds = None

    return None 

def dswxhls_binarize(fm: flood_map) -> flood_map: 
    """
    This function is designed to binarize the DSWx-HLS WTR product. 

    We choose to not use the BWTR product as it considers partial surface water to be water, 
    and anecdotal evidence appears to show that partial surface water can overpredict water
    """
    assert fm.product == 'DSWx_HLS', 'Only DSWx_HLS can be used for the dswxhls_binarize function'
    #assert fm.layer == 'water', 'Only DSWx_HLS can be used for the dswxhls_binarize function'
    # TODO fix fm.layer, this is getting broken on binarize step

    fm_filepath = fm.filepath
    #print(f'filepath: {fm_filepath}')
    parent_dir = fm_filepath.parent
    binary_dswxhls = parent_dir / 'DSWx-HLS_B01_WTR_binary.tif'
 
    dswxhls_open = gdal.Open(fm_filepath)            # Open the dataset
    dswxhls_band = dswxhls_open.GetRasterBand(1) # Get the first and only band
    dswxhls_data = dswxhls_band.ReadAsArray()    # Read the data as an array 

    ########### Set Nonwater Pixels to 0 ###########
    # Pixel Values of 252 are snow or ice for DSWx-HLS WTR layer
    dswxhls_data[dswxhls_data == 252] = 0 

    # Nonwater pixels are already set to 0 in DSWx_HLS WTR Layer so we do not need to change them. 

    # Pixel Values of 2 are partial surface water for DSWx-HLS WTR layer 
    dswxhls_data[dswxhls_data == 2] = 0
    # NOTE THAT WE INTENTIONALLY SET PARTIAL SURFACE WATER TO BE NONWATER 
     

    ########### Set Water Pixels to 1 ############
    # Set Ocean Masked Pixels to be equal to 1 
    dswxhls_data[dswxhls_data == 254] = 1 

    # Open Water values are 1 in DSWx_HLS WTR later so we do not need to change them 

    ############# Set Masked Pixels to 2 #################
    # Pixel Values of 253 are associated with clouds 
    dswxhls_data[dswxhls_data == 253] = 2 
    dswxhls_data[dswxhls_data == 255] = 2


    ######### Create Output Raster ############ 
    driver = gdal.GetDriverByName('GTiff')            # Get the GTiff Driver
    out_ds = driver.Create(                           # Use the Create Method to create the dataset
        binary_dswxhls,
        dswxhls_open.RasterXSize,                     # Get the X Size of the Input DSWx-HLS image
        dswxhls_open.RasterYSize,                     # Get the Y Size of the Input DSWx-HLS image
        1,                                            # Number of bands in the output
        gdal.GDT_Byte                                 # Get the datatype of the input DSWx-HLS image
    )                                                 # TODO we may want to harmonize the data type

    ####### Copy Spatial Metadata ##########
    out_ds.SetGeoTransform(dswxhls_open.GetGeoTransform())      # Set the geotransform of the output 
    out_ds.SetProjection(dswxhls_open.GetProjection())          # Set the projection of the output 

    ############ Write Modified Array ########## 
    out_band = out_ds.GetRasterBand(1)                          # Get the first band of the output image
    out_band.SetNoDataValue(2)                                  # Flag masked pixels as nodata 
    out_band.WriteArray(dswxhls_data)                           # Write the modified array to this band of the output dataset 

    ########## Clean Up ##########################
    out_band.FlushCache()
    out_band = None 
    dswxhls_band = None 
    dswxhls_open = None 
    out_ds = None

    #print(f"Binary Map printed to {binary_dswxhls}")

def dswxs1_binarize(fm: flood_map) -> flood_map:
    """
    This function is designed to binarize the DSWx-HLS BWTR product
    """
    assert fm.product == 'DSWx_S1', 'Only DSWx_S1 can be used for the dswxs1_binarize function'
    assert fm.layer == 'binary_water', 'Only the binary_water layer can be used for the dswxs1_binarize function'

    fm_filepath = fm.filepath 
    parent_dir = fm_filepath.parent 

    binary_dswxs1 = parent_dir / 'DSWx-S1_B02_BWTR_binary.tif'

    dswxs1_open = gdal.Open(fm_filepath)
    dswxs1_band = dswxs1_open.GetRasterBand(1)
    dswxs1_data = dswxs1_band.ReadAsArray()

    ############# Set Nonwater Pixels to 0 #########
    # Pixel Values of 250 are areas where HAND is above the threshold, so they are assumed to be 0 
    dswxs1_data[dswxs1_data == 250] = 0 

    # Nonwater pixels are already set to 0 by DSWx_S1 binary_water layer

    ############ Set water Pixels to 1 #############
    # DSWx_S1 binary_water layer always has 1 set to water, so we don't need to change anything here.

    ############ Set Masked Pixels to 2 ############
    # Pixel values of 251 are layover or shadow masked in DSWx_S1 binary_water layer 
    dswxs1_data[dswxs1_data == 251] = 2 

    # Pixel values of 255 are no data or fill values in the DSWx_S1 binary_water layer 
    dswxs1_data[dswxs1_data == 255] = 2

    ############ Create Output Raster Using the Same Driver ##########################

    driver = gdal.GetDriverByName('GTiff')   # Get the GTiff Driver 
    out_ds = driver.Create(                  # Use the Create Method to create the dataset.
        binary_dswxs1, 
        dswxs1_open.RasterXSize,             # Get the X Size of the Input DSWx_S1 image
        dswxs1_open.RasterYSize,             # Get the Y Size of the Input DSWx_S1 image
        1,                                   # Get the Number of Bands in the output
        gdal.GDT_Byte                        # Get the datatype of the input DSWx_S1 image
    )

    ################ Copy Spatial Metadata ##############
    out_ds.SetGeoTransform(dswxs1_open.GetGeoTransform())    # Set the geotransform of the output 
    out_ds.SetProjection(dswxs1_open.GetProjection())        # Set the projection of the output 

    ################ Write Modified Array ################
    out_band = out_ds.GetRasterBand(1)                       # Get the first (and only) band of the output image 
    out_band.SetNoDataValue(2)                               # Flag masked pixels as nodata                       
    out_band.WriteArray(dswxs1_data)                         # Write the modified array to this band of the output data

    ################ Clean Up ###########################
    out_band.FlushCache()
    out_band = None 
    dswxs1_band = None 
    dswxs1_open = None 
    out_ds = None

    #print(f"Binary Map printed to {binary_dswxs1}")

    return None

#my_hls_str = '/home/mmaganini/Documents/oneflood_ancil/igarss/data/OPERA_L3_DSWx-HLS_T15SYU_20250411T164701Z_20250413T082705Z_S2A_30_v1.0_B01_WTR.tif'

#my_hls_fm = flood_map(my_hls_str)
#dswxhls_binarize(my_hls_fm)

#my_s1_str = '/home/mmaganini/Documents/oneflood_ancil/igarss/data/OPERA_L3_DSWx-S1_T15SYU_20250410T000343Z_20250410T125932Z_S1A_30_v1.0_B02_BWTR.tif'

#my_s1_fm = flood_map(my_s1_str)
#dswxs1_binarize(my_s1_fm)

#vfm_str = '/home/mmaganini/Documents/oneflood_ancil/igarss/data/VIIRS-Flood-1day-GLB019_v2r0_blend_s202504101811320_e202504102046340_c202504110319085.tif'

#my_vfm_fm = flood_map(vfm_str)

#vfm_binarize(my_vfm_fm)