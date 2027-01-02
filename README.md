# Oneflood
OneFlood aims to facilitate the access to satellite-dervied surface water extent products. The intended end user for this software are emergency managers and first responders that want quick, easy access to

**Please note this package is in the early development stages and does not yet support full command line functionality**

# Prerequisites 

In order to use this code and follow these instructions, you must have the following 

* Git 
    * You can run ```bash git --version ``` in your terminal to check this.
* conda
    * You can run ```bash conda --version ``` in your terminal to check this 
* A NASA Earthdata Login Account. You can create an account by going to [this website](https://urs.earthdata.nasa.gov/users/new)

# Instructions

## Step 1: Download the Source Code

```bash
git clone https://github.com/mickymags/oneflood.git
```

## Step 2: Installation

We have provided multiple ways to install OneFlood to ensure interoperability between operating systems 

**Step 2 Option 1: YAML file**

Run the below code after running the code in Step 1 
```bash
cd oneflood
conda install -f oneflood_env.yaml
conda activate oneflood
```
This may take some time (and appear to be stalling on the Solving environment step). 
For a faster download, consider using mamba rather than conda. 

**Step 2 Option 2: Install using Pixi (IN PROGRESS)**
Pixi allows for a reproducible environment that shares interoperability between operating systems. This package was developed on a Linux machine so this option is recommended if you are on Mac or Windows. 

```bash
pixi install 
pixi run oneflood --help
```

**Step 2 Option 3: Install Using PyPI (IN PROGRESS)** 

By the launch of OneFlood Version 1, we hope to make oneflood available via the Python Package Index


## Step 3: Usage 

OneFlood supports the command-line usage, supporting several functions. To see all of the functions that are available in Oneflood, you can run 

```bash
oneflood -h
```

Currently, the following methods are supported by oneflood 

* setup-netrc 
* dataset_info
* dl_dswx_hls

### General Usage

All of these methods have been designed to accept the same parameters from the end user. In simplest terms, they take a region of interest and a time period of interest from the user, and deliver a flood map as a tif file. 

This method will provide you with the overpass dates and times of flood products for a region of interest and time period of interest. 

We support the following formats of region of interest

* BBOX: User-defined bounding box containing a minimum/maximum longitude and latitude
* Shapefile: Shapefile defining region of interest in latitude/longitude
* geojson: Geojson defining the region of interest in latitude and longitude

We support the following formats of time period of interest 

* Date of Interest 
* Time of Interest
    * UTC: Coordinated Universal Time 
    * Local Time 
* Buffer 
    * The number of hours before and after the datetime of interest to search for flood products.

You can see all of the parameters that should be fed to each method by using the -h flag. An example is shown below 

```bash 
oneflood setup-netrc -h
```

### Individual Methods
**setup-netrc method**
This function should be run first, as it will allow you to interact with NASA Data Servers. 

```bash 
oneflood setup-netrc --username YOUR_EARTHDATA_USERNAME --password YOUR_EARTHDATA_PASSWORD
```

You will only need to run this method one time to create a .netrc file on your local machine. 

**dataset_info method**

The dataset_info method will show all of the supported flood products that are available for the user-defined region and time period of interest. It is recommended that you run this method before running any of the methods below to determine the availability of flood products for your time period and study area. 

This is shown below using the bbox format of region of interest and a simple utc-defined time period of interest. For a full explanation, run the help function as shown above, or refer to the general usage section above. 

```bash
oneflood dataset_availability --bbox -90.25 35.11 -89.90 35.35 --date 2025-04-09
```

**dl_dswx_hls method**

This function will download the DSWx-HLS flood product for a user-defined region and time period of interest. An example is shown below for a simple region and date of interest. For a full explanation, run the help function as shown above, or refer to the general usage section above. 

```bash 
oneflood dl_dswx_hls --bbox -90.25 35.11 -89.90 35.35 --date 2025-04-09
```

**dl_dswx_s1 method**
This function will download the DSWx-S1 flood product for a user-defined region and time period of interest. An example is shown below for a simple region and date of interest. For a full explanation, run the help function as shown above, or refer to the general usage section above. 

```bash 
oneflood dl_dswx_s1 --bbox -90.25 35.11 -89.90 35.35 --date 2025-04-10
```

## Future Work 

We are working to release V 0.1 by June 2027. 

V 0.1: Present 

* dataset_info: Will display the spatial resolution & extent, temporal resolution & extent, and latency for each flood product. 
* dl_vfm_method: Will download the VFM flood product
* dl_dswx_ni method: Will download the DSWx-NI flood product (expected to drop sometime in 2027).
* dl_mcdwd method: Will download the MCDWD flood product (Only available before Dec 1, 2026)
* dl_lowlatency_nisar method: Will download a customized version of the DSWx-NI product that delivers the product more rapidly. 
* decision_tree method: Will download all available flood products, and synthesize a single flood map based on the availability of different flood products 
* harmonization method: Will synthesize a flood product at a user-defined time of interest based on a relationship between surface water extent and rainfall and gauge data.

V 0.2: Past 
GFM is available for entire historical record 
DSWx-HLS will have to be customized 















