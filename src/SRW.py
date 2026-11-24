#%%read in netcdf files
#Import packages
import numpy as np
import pandas as pd
import xarray as xr
import matplotlib.pyplot as plt

#%%Read in data URL: HYCOM GOFS 3.1 analysis (GLBy0.08, expt 93.0), accessed over OPeNDAP
url = "http://tds.hycom.org/thredds/dodsC/GLBy0.08/expt_93.0/ts3z/2023"
ds = xr.open_dataset(
    url,
    drop_variables="tau"
)
#%%
#ds["time"] = pd.to_datetime("2000-01-01") + pd.to_timedelta(ds["time"].values, unit="h")
print(ds.time.values[[0, -1]])

#%%Set boundaries for CA EEZ: N, S, W, E in HYCOM's 0-360 convention
N, S, W, E = 42.0, 30.5, 230.0, 243.5


#%%subset to surface water temperature, year 2023, and CA EEZ
sst = (
    ds["water_temp"]
    .isel(depth=0) # surface layer (depth = 0 m)
    .sel(lat=slice(S, N), lon=slice(W, E))
    .sel(time=slice("2023-01-30", "2023-01-31")) #set to be for full year 2023
)

#%%download just the subset
sst = sst.load()

#writes the sst DataArray to a NetCDF file on disk - figure out how to set working directory
#sst.to_netcdf("hycom_ca_eez_sst.nc")

print(sst)
